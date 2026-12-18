"use server";

import { revalidatePath } from "next/cache";
import type { Grade } from "ts-fsrs";
import { getSessionProfile } from "@/lib/supabase/server";
import { scheduler, toFsrs, type CardState, type Flashcard } from "@/lib/flashcards";
import { buildQueue, loadCards, loadEntries, loadSettings } from "@/lib/study";

export async function fetchQueue(deck: string, includeDrafts: boolean, tzOffset: number) {
  const { supabase, user, isAdmin } = await getSessionProfile();
  if (!user) throw new Error("Sign in to study.");
  return buildQueue(supabase, user.id, deck, { includeDrafts: includeDrafts && isAdmin, tzOffset });
}

export async function rateCard(cardId: number, ord: number, rating: number, durationMs: number) {
  const { supabase, user } = await getSessionProfile();
  if (!user) throw new Error("Sign in to study.");
  if (![1, 2, 3, 4].includes(rating)) throw new Error("Bad rating.");
  const [{ data: prev }, settings] = await Promise.all([
    supabase.from("card_states").select("*").eq("user_id", user.id).eq("card_id", cardId).eq("ord", ord).maybeSingle(),
    loadSettings(supabase, user.id),
  ]);
  const now = new Date();
  const before = prev as CardState | null;
  const { card } = scheduler(settings.retention).next(toFsrs(before, now), now, rating as Grade);
  const next = {
    user_id: user.id,
    card_id: cardId,
    ord,
    due: card.due.toISOString(),
    stability: card.stability,
    difficulty: card.difficulty,
    elapsed_days: card.elapsed_days,
    scheduled_days: card.scheduled_days,
    learning_steps: card.learning_steps,
    reps: card.reps,
    lapses: card.lapses,
    state: card.state,
    last_review: now.toISOString(),
    suspended: false,
  };
  const [{ error }] = await Promise.all([
    supabase.from("card_states").upsert(next),
    supabase.from("card_reviews").insert({
      user_id: user.id, card_id: cardId, ord, rating,
      state: before ? before.state : 0,
      elapsed_days: card.elapsed_days, scheduled_days: card.scheduled_days,
      duration_ms: Math.min(Math.max(0, Math.round(durationMs)), 600000),
    }),
  ]);
  if (error) throw new Error(error.message);
  return next as unknown as CardState;
}

export async function suspendCard(cardId: number, ord: number, suspended: boolean) {
  const { supabase, user } = await getSessionProfile();
  if (!user) return;
  const { data: prev } = await supabase.from("card_states").select("card_id").eq("user_id", user.id).eq("card_id", cardId).eq("ord", ord).maybeSingle();
  if (prev) await supabase.from("card_states").update({ suspended }).eq("user_id", user.id).eq("card_id", cardId).eq("ord", ord);
  else await supabase.from("card_states").insert({ user_id: user.id, card_id: cardId, ord, due: new Date().toISOString(), suspended });
}

export async function flagCard(cardId: number, note: string) {
  const { supabase, user } = await getSessionProfile();
  if (!user) throw new Error("Sign in first.");
  const text = note.trim().slice(0, 1000);
  if (!text) throw new Error("Say what looks wrong.");
  const { error } = await supabase.from("card_flags").insert({ card_id: cardId, user_id: user.id, note: text });
  if (error) throw new Error(error.message);
}

export async function saveStudySettings(formData: FormData) {
  const { supabase, user } = await getSessionProfile();
  if (!user) return;
  const clamp = (v: FormDataEntryValue | null, lo: number, hi: number, d: number) => {
    const n = Number(v);
    return Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d;
  };
  await supabase.from("study_settings").upsert({
    user_id: user.id,
    new_per_day: Math.round(clamp(formData.get("new_per_day"), 0, 200, 20)),
    max_reviews: Math.round(clamp(formData.get("max_reviews"), 10, 2000, 200)),
    retention: clamp(formData.get("retention"), 0.7, 0.97, 0.9),
    updated_at: new Date().toISOString(),
  });
  revalidatePath("/study");
}

// ---------- Admin: drafts, publishing and review --------------------------

async function requireAdmin() {
  const s = await getSessionProfile();
  if (!s.user || !s.isAdmin) throw new Error("Only the site admin can do this.");
  return s;
}

const ENTRY_TABLE = { pathology: "pathology_entries", basic_science: "basic_science_topics" } as const;
const ENTRY_PATH = { pathology: "/pathology", basic_science: "/basic-science" } as const;

export async function setCardPublished(cardId: number, published: boolean, path: string) {
  const { supabase } = await requireAdmin();
  await supabase.from("flashcards").update({ published }).eq("id", cardId);
  revalidatePath(path);
}

export async function publishEntryCards(itemType: "pathology" | "basic_science", itemId: number, path: string) {
  const { supabase } = await requireAdmin();
  await supabase.from("flashcards").update({ published: true }).eq("item_type", itemType).eq("item_id", itemId);
  revalidatePath(path);
}

export async function saveCard(cardId: number, path: string, formData: FormData) {
  const { supabase } = await requireAdmin();
  const s = (k: string) => String(formData.get(k) ?? "").trim().slice(0, 2000);
  await supabase.from("flashcards").update({ front: s("front"), back: s("back"), extra: s("extra") }).eq("id", cardId);
  revalidatePath(path);
}

export async function deleteCard(cardId: number, path: string) {
  const { supabase } = await requireAdmin();
  await supabase.from("flashcards").delete().eq("id", cardId);
  revalidatePath(path);
}

export async function addCard(itemType: "pathology" | "basic_science", itemId: number, path: string, formData: FormData) {
  const { supabase } = await requireAdmin();
  const s = (k: string) => String(formData.get(k) ?? "").trim().slice(0, 2000);
  const kind = s("kind") === "cloze" ? "cloze" : "basic";
  if (!s("front")) return;
  await supabase.from("flashcards").insert({
    key: `manual:${itemType}:${itemId}:${Date.now()}`,
    item_type: itemType, item_id: itemId, kind,
    front: s("front"), back: kind === "cloze" ? "" : s("back"), extra: s("extra"),
    tags: ["manual"], sort: 500, published: false,
  });
  revalidatePath(path);
}

export async function resolveFlag(flagId: number) {
  const { supabase } = await requireAdmin();
  await supabase.from("card_flags").update({ resolved: true }).eq("id", flagId);
  revalidatePath("/study/manage");
}

export async function markEntryReviewed(itemType: "pathology" | "basic_science", itemId: number, path: string) {
  const { supabase, user } = await requireAdmin();
  const today = new Date();
  const due = new Date(today);
  due.setFullYear(due.getFullYear() + 1);
  await supabase.from(ENTRY_TABLE[itemType]).update({
    verified_level: "author",
    reviewed_at: today.toISOString().slice(0, 10),
    reviewed_by: user!.id,
    review_due: due.toISOString().slice(0, 10),
  }).eq("id", itemId);
  revalidatePath(path);
  revalidatePath(ENTRY_PATH[itemType]);
}

// ---------- Export --------------------------------------------------------

export async function exportCards(deck: string, includeDrafts: boolean) {
  const { supabase, isAdmin, user } = await getSessionProfile();
  if (!user) throw new Error("Sign in first.");
  const [cards, ents] = await Promise.all([loadCards(supabase, deck, includeDrafts && isAdmin), loadEntries(supabase)]);
  const sub = new Map(ents.subsites.map((s) => [s.id, s.name]));
  const entry = (c: Flashcard) => {
    const e = (c.item_type === "pathology" ? ents.pathology : ents.basic_science).find((x) => x.id === c.item_id);
    return {
      name: e?.name || "Untitled",
      slug: e?.slug || "",
      subsite: (e?.subsite_id && sub.get(e.subsite_id)) || "General",
      section: c.item_type === "pathology" ? "Pathology" : "Basic science",
      path: (c.item_type === "pathology" ? "/pathology/" : "/basic-science/") + (e?.slug || ""),
    };
  };
  return cards.map((c) => ({ card: c, entry: entry(c) }));
}
