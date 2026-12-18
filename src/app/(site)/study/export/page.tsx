import Link from "next/link";
import AnkiExport from "@/components/AnkiExport";
import { getSessionProfile } from "@/lib/supabase/server";
import { loadEntries } from "@/lib/study";

export const metadata = { title: "Export to Anki" };

export default async function ExportPage({ searchParams }: { searchParams: Promise<{ drafts?: string }> }) {
  const { drafts } = await searchParams;
  const { supabase, isAdmin } = await getSessionProfile();
  const withDrafts = isAdmin && drafts === "1";
  const ents = await loadEntries(supabase);
  const decks = [
    { key: "all", label: "Everything" },
    { key: "pathology", label: "Pathology" },
    { key: "basic_science", label: "Basic science" },
    ...ents.subsites.map((s) => ({ key: `subsite:${s.id}`, label: s.name })),
  ];
  return (
    <>
      <Link href="/study" className="small">← Study</Link>
      <header className="stack" style={{ gap: 6 }}>
        <h1 className="page-title">Export to Anki</h1>
        <p className="muted" style={{ margin: 0, maxWidth: 640 }}>
          Download a deck file (.apkg) and open it with Anki on your computer or phone. Cards keep their tags and a link back to the Otobrain entry they came from.
          Image occlusion cards come across as picture cards, so no Anki add-on is needed. Re-importing a newer export updates the same notes instead of duplicating them.
        </p>
      </header>
      {withDrafts && <div className="warn">Drafts are included in this export. Don&apos;t share it until the cards are published.</div>}
      <AnkiExport decks={decks} drafts={withDrafts} />
      <p className="small muted">Your reviews inside Otobrain and inside Anki are tracked separately.</p>
    </>
  );
}
