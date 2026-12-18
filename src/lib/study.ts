// Server-side study queue: which cards are due, which new cards to introduce,
// and the counts shown on the Study page.
//
// Design choices, each answering a common complaint about flashcard tools:
// - Backlog: reviews are capped per day (most overdue first) and new cards
//   pause while a backlog exists, so a missed week never becomes a wall.
// - Relevance: decks follow the library (section, subsite, entry), so users
//   study what they are working on instead of a 30,000-card firehose.
// - Siblings: only one cloze from the same card is introduced per day.
// - Trust: only published cards (each tied to a checked entry) reach users.

import type { SupabaseClient } from "@supabase/supabase-js";
import { cardOrds, type CardState, type Flashcard, type QueueItem } from "@/lib/flashcards";

export type Deck = { key: string; label: string };
export type Settings = { new_per_day: number; max_reviews: number; retention: number };
export const DEFAULT_SETTINGS: Settings = { new_per_day: 20, max_reviews: 200, retention: 0.9 };

type EntryRef = { id: number; slug: string; name: string; subsite_id: number | null };

export async function loadEntries(supabase: SupabaseClient) {
  const [{ data: path }, { data: bs }, { data: subsites }] = await Promise.all([
    supabase.from("pathology_entries").select("id, slug, name, subsite_id"),
    supabase.from("basic_science_topics").select("id, slug, name, subsite_id"),
    supabase.from("subsites").select("id, name, sort").order("sort"),
  ]);
  return {
    pathology: (path || []) as EntryRef[],
    basic_science: (bs || []) as EntryRef[],
    subsites: (subsites || []) as { id: number; name: string }[],
  };
}

export async function loadCards(supabase: SupabaseClient, deck: string, includeDrafts: boolean) {
  let q = supabase.from("flashcards").select("*").order("item_type").order("item_id").order("sort");
  if (!includeDrafts) q = q.eq("published", true);
  const [kind, id] = deck.split(":");
  if (kind === "pathology" || kind === "basic_science") {
    q = q.eq("item_type", kind);
    if (id) q = q.eq("item_id", Number(id));
  }
  const { data } = await q;
  let cards = (data || []) as Flashcard[];
  if (kind === "subsite" && id) {
    const ents = await loadEntries(supabase);
    const inSub = (t: "pathology" | "basic_science") => new Set(ents[t].filter((e) => e.subsite_id === Number(id)).map((e) => e.id));
    const p = inSub("pathology"), b = inSub("basic_science");
    cards = cards.filter((c) => (c.item_type === "pathology" ? p : b).has(c.item_id));
  }
  return cards;
}

export async function loadSettings(supabase: SupabaseClient, userId: string): Promise<Settings> {
  const { data } = await supabase.from("study_settings").select("new_per_day, max_reviews, retention").eq("user_id", userId).maybeSingle();
  return data ? { ...data, retention: Number(data.retention) } : DEFAULT_SETTINGS;
}

export function dayStart(tzOffsetMin: number, now = new Date()) {
  // Local midnight for a browser whose getTimezoneOffset() is tzOffsetMin.
  const local = new Date(now.getTime() - tzOffsetMin * 60000);
  local.setUTCHours(0, 0, 0, 0);
  return new Date(local.getTime() + tzOffsetMin * 60000);
}

export async function buildQueue(
  supabase: SupabaseClient,
  userId: string,
  deck: string,
  opts: { includeDrafts: boolean; tzOffset: number },
) {
  const now = new Date();
  const [cards, settings, ents] = await Promise.all([
    loadCards(supabase, deck, opts.includeDrafts),
    loadSettings(supabase, userId),
    loadEntries(supabase),
  ]);
  const ids = cards.map((c) => c.id);
  const since = dayStart(opts.tzOffset, now).toISOString();
  const [{ data: states }, { data: today }] = await Promise.all([
    ids.length ? supabase.from("card_states").select("*").eq("user_id", userId).in("card_id", ids) : Promise.resolve({ data: [] }),
    supabase.from("card_reviews").select("card_id, ord, state").eq("user_id", userId).gte("reviewed_at", since),
  ]);
  const stateMap = new Map<string, CardState>();
  for (const s of (states || []) as CardState[]) stateMap.set(`${s.card_id}:${s.ord}`, s);
  const newDoneToday = new Set((today || []).filter((r) => r.state === 0).map((r) => `${r.card_id}:${r.ord}`)).size;
  const reviewsToday = (today || []).filter((r) => r.state !== 0).length;

  const entryOf = (c: Flashcard) => {
    const list = c.item_type === "pathology" ? ents.pathology : ents.basic_science;
    const e = list.find((x) => x.id === c.item_id);
    return { section: (c.item_type === "pathology" ? "pathology" : "basic-science") as "pathology" | "basic-science", slug: e?.slug || "", name: e?.name || "" };
  };

  const due: QueueItem[] = [];
  const fresh: QueueItem[] = [];
  let learned = 0, suspended = 0, total = 0;
  for (const c of cards) {
    for (const ord of cardOrds(c)) {
      total++;
      const s = stateMap.get(`${c.id}:${ord}`) || null;
      if (s?.suspended) { suspended++; continue; }
      if (!s) fresh.push({ card: c, ord, state: null, entry: entryOf(c) });
      else {
        learned++;
        if (new Date(s.due) <= now) due.push({ card: c, ord, state: s, entry: entryOf(c) });
      }
    }
  }
  due.sort((a, b) => new Date(a.state!.due).getTime() - new Date(b.state!.due).getTime());
  const reviewRoom = Math.max(0, settings.max_reviews - reviewsToday);
  const reviews = due.slice(0, reviewRoom);
  const backlog = due.length > reviewRoom;

  // New cards: paused during a backlog; one cloze per card per day.
  const newRoom = backlog ? 0 : Math.max(0, settings.new_per_day - newDoneToday);
  const seen = new Set<number>();
  const newItems: QueueItem[] = [];
  for (const it of fresh) {
    if (newItems.length >= newRoom) break;
    if (seen.has(it.card.id)) continue;
    seen.add(it.card.id);
    newItems.push(it);
  }

  // Interleave: one new card after every few reviews.
  const items: QueueItem[] = [];
  const step = newItems.length ? Math.max(1, Math.floor(reviews.length / newItems.length)) : 0;
  let n = 0;
  reviews.forEach((r, i) => {
    items.push(r);
    if (step && (i + 1) % step === 0 && n < newItems.length) items.push(newItems[n++]);
  });
  while (n < newItems.length) items.push(newItems[n++]);

  return {
    items,
    settings,
    stats: {
      total, learned, suspended,
      dueNow: due.length, reviewsToday, newDoneToday,
      newAvailable: fresh.length, backlog, reviewCap: settings.max_reviews,
      minutes: Math.max(1, Math.round((reviews.length * 8 + newItems.length * 20) / 60)),
    },
  };
}
