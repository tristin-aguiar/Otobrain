import Link from "next/link";
import CardList from "@/components/CardList";
import { getSessionProfile } from "@/lib/supabase/server";
import type { Flashcard } from "@/lib/flashcards";
import { loadEntries } from "@/lib/study";
import { publishEntryCards, resolveFlag } from "@/lib/study-actions";

export const metadata = { title: "Review flashcard drafts" };

export default async function ManagePage() {
  const { supabase, isAdmin } = await getSessionProfile();
  if (!isAdmin) return <div className="empty">Only the site admin can review drafts.</div>;
  const [{ data: drafts }, { data: flags }, ents] = await Promise.all([
    supabase.from("flashcards").select("*").eq("published", false).order("item_type").order("item_id").order("sort"),
    supabase.from("card_flags").select("id, card_id, note, created_at").eq("resolved", false).order("created_at", { ascending: false }),
    loadEntries(supabase),
  ]);
  const cards = (drafts || []) as Flashcard[];
  const groups = new Map<string, Flashcard[]>();
  for (const c of cards) {
    const k = `${c.item_type}:${c.item_id}`;
    groups.set(k, [...(groups.get(k) || []), c]);
  }
  const entryOf = (k: string) => {
    const [t, id] = k.split(":");
    const e = (t === "pathology" ? ents.pathology : ents.basic_science).find((x) => x.id === Number(id));
    return { t: t as "pathology" | "basic_science", id: Number(id), name: e?.name || "Unknown", href: `/${t === "pathology" ? "pathology" : "basic-science"}/${e?.slug}` };
  };
  return (
    <>
      <Link href="/study" className="small">← Study</Link>
      <header className="stack" style={{ gap: 6 }}>
        <h1 className="page-title">Review flashcard drafts</h1>
        <p className="muted" style={{ margin: 0 }}>{cards.length} draft cards. Nothing here is visible to other users until you publish it. You can also preview drafts in a real session from Study with &quot;Include drafts&quot;.</p>
      </header>
      {(flags || []).length > 0 && (
        <section className="card">
          <h2>Error reports</h2>
          {(flags || []).map((f) => (
            <form key={f.id} action={resolveFlag.bind(null, f.id)} className="between" style={{ borderTop: "1px solid var(--border)", paddingTop: 8 }}>
              <span className="small">Card {f.card_id}: {f.note}</span>
              <button className="btn btn-sm" type="submit">Mark resolved</button>
            </form>
          ))}
        </section>
      )}
      {[...groups.entries()].map(([k, list]) => {
        const e = entryOf(k);
        return (
          <section key={k} className="card">
            <div className="between">
              <h2><Link href={e.href}>{e.name}</Link> <span className="muted small">{list.length} drafts</span></h2>
              <form action={publishEntryCards.bind(null, e.t, e.id, "/study/manage")}><button className="btn btn-sm" type="submit">Publish all {list.length}</button></form>
            </div>
            <CardList cards={list} isAdmin path="/study/manage" />
          </section>
        );
      })}
      {!cards.length && <div className="empty">No drafts waiting.</div>}
    </>
  );
}
