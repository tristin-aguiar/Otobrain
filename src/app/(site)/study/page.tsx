import Link from "next/link";
import { getSessionProfile } from "@/lib/supabase/server";
import { cardOrds, type CardState } from "@/lib/flashcards";
import { loadCards, loadEntries, loadSettings } from "@/lib/study";
import { saveStudySettings } from "@/lib/study-actions";

export const metadata = { title: "Study" };

type DeckRow = { key: string; label: string; detail?: string; total: number; due: number; fresh: number; learned: number };

export default async function StudyPage({ searchParams }: { searchParams: Promise<{ drafts?: string }> }) {
  const { drafts } = await searchParams;
  const { supabase, user, isAdmin } = await getSessionProfile();
  if (!user) return null;
  const withDrafts = isAdmin && drafts === "1";
  const [cards, ents, settings] = await Promise.all([loadCards(supabase, "all", withDrafts), loadEntries(supabase), loadSettings(supabase, user.id)]);
  const { data: states } = cards.length
    ? await supabase.from("card_states").select("card_id, ord, due, state, suspended").eq("user_id", user.id)
    : { data: [] };
  const sm = new Map<string, Pick<CardState, "due" | "state" | "suspended">>();
  for (const s of states || []) sm.set(`${s.card_id}:${s.ord}`, s);
  const now = Date.now();
  const subOf = (t: string, id: number) => (t === "pathology" ? ents.pathology : ents.basic_science).find((e) => e.id === id)?.subsite_id ?? null;

  const rows = new Map<string, DeckRow>();
  const bump = (key: string, label: string, kind: "due" | "fresh" | "learned" | "none", detail?: string) => {
    const r = rows.get(key) || { key, label, detail, total: 0, due: 0, fresh: 0, learned: 0 };
    r.total++;
    if (kind !== "none") r[kind]++;
    if (kind === "due") r.learned++;
    rows.set(key, r);
  };
  for (const c of cards) {
    for (const ord of cardOrds(c)) {
      const s = sm.get(`${c.id}:${ord}`);
      const kind = s?.suspended ? "none" : !s ? "fresh" : new Date(s.due).getTime() <= now ? "due" : "learned";
      bump("all", "Everything", kind);
      bump(c.item_type, c.item_type === "pathology" ? "Pathology" : "Basic science", kind);
      const sub = subOf(c.item_type, c.item_id);
      if (sub) bump(`subsite:${sub}`, ents.subsites.find((x) => x.id === sub)?.name || "Subsite", kind, "Subsite");
    }
  }
  const order = ["all", "pathology", "basic_science", ...[...rows.keys()].filter((k) => k.startsWith("subsite:"))];
  const list = order.map((k) => rows.get(k)).filter(Boolean) as DeckRow[];
  const q = withDrafts ? "&drafts=1" : "";

  return (
    <>
      <header className="between">
        <div className="stack" style={{ gap: 6 }}>
          <div className="row"><span className="tag tag-shared">Study</span><span className="small muted">Flashcards from the library, scheduled with spaced repetition (FSRS).</span></div>
          <h1 className="page-title">Study</h1>
        </div>
        <div className="row">
          <Link className="btn" href={`/study/export${withDrafts ? "?drafts=1" : ""}`}>Export to Anki</Link>
          {isAdmin && <Link className="btn" href="/study/manage">Review drafts</Link>}
        </div>
      </header>

      {isAdmin && (
        <div className="row small">
          <Link className={"chip" + (!withDrafts ? " on" : "")} href="/study">Published cards</Link>
          <Link className={"chip" + (withDrafts ? " on" : "")} href="/study?drafts=1">Include drafts (only you)</Link>
        </div>
      )}

      {list.length === 0 ? (
        <div className="empty">No flashcards are published yet. They appear here as library entries are reviewed and published.</div>
      ) : (
        <ul className="list-rows">
          {list.map((d) => (
            <li key={d.key}>
              <div className="list-row" style={{ gap: 14 }}>
                <span className="stack" style={{ gap: 2, flex: 1, minWidth: 0 }}>
                  <span className="list-row-title">{d.label}</span>
                  <span className="small muted">{d.total} cards · {d.due} due · {d.fresh} new · {d.learned} learned</span>
                </span>
                <Link className={"btn btn-sm" + (d.due || d.fresh ? " btn-primary" : "")} href={`/study/session?deck=${encodeURIComponent(d.key)}&label=${encodeURIComponent(d.label)}${q}`}>
                  {d.due ? `Review ${d.due}` : d.fresh ? "Start" : "Open"}
                </Link>
              </div>
            </li>
          ))}
        </ul>
      )}

      <details className="card">
        <summary style={{ cursor: "pointer", fontWeight: 600 }}>Your study settings</summary>
        <form action={saveStudySettings} className="stack" style={{ gap: 12, marginTop: 10 }}>
          <div className="grid-auto" style={{ gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))" }}>
            <label className="field">New cards per day<input name="new_per_day" type="number" min={0} max={200} defaultValue={settings.new_per_day} /></label>
            <label className="field">Review cap per day<input name="max_reviews" type="number" min={10} max={2000} defaultValue={settings.max_reviews} /></label>
            <label className="field">Target recall<select name="retention" defaultValue={String(settings.retention)}>
              {[0.8, 0.85, 0.9, 0.93, 0.95].map((r) => <option key={r} value={r}>{Math.round(r * 100)}%{r === 0.9 ? " (recommended)" : ""}</option>)}
            </select></label>
          </div>
          <p className="small muted" style={{ margin: 0 }}>Higher recall means more reviews each day. If you fall behind, Study shows the most overdue cards first, up to your cap, and pauses new cards until you catch up.</p>
          <div className="row"><button className="btn btn-primary btn-sm" type="submit">Save settings</button></div>
        </form>
      </details>
    </>
  );
}
