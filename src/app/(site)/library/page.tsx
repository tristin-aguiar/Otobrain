import Link from "next/link";
import { getSessionProfile } from "@/lib/supabase/server";
import { hiddenLibrarySections } from "@/lib/library-visibility";

export const metadata = { title: "Library" };

const SECTIONS = [
  { key: "study", title: "Study", lead: "Flashcards with spaced repetition, plus Anki export." },
  { key: "this-week", title: "This week in Otolaryngology", lead: "Didactics, grand rounds and posts." },
  { key: "curriculum", title: "Curriculum", lead: "Textbook chapters, your reading plan and private notes." },
  { key: "pathology", title: "Pathology", lead: "Disease entries by anatomical subsite." },
  { key: "radiology", title: "Radiology", lead: "How to order and read each study." },
  { key: "basic-science", title: "Basic science", lead: "The science behind the clinical picture." },
];

// The Library tab on phones: one place for the shared library sections.
export default async function LibraryPage() {
  const { supabase, isAdmin } = await getSessionProfile();
  const hidden = await hiddenLibrarySections(supabase, isAdmin);
  const shown = SECTIONS.filter((s) => s.key === "this-week" || s.key === "study" || !hidden.includes(s.key));
  return (
    <div className="home">
      <h1 className="page-title">Library</h1>
      <ul className="list-rows">
        {shown.map((s) => (
          <li key={s.key}>
            <Link href={`/${s.key}`} className="list-row">
              <span className="stack" style={{ gap: 2, flex: 1, minWidth: 0 }}>
                <span className="list-row-title">{s.title}</span>
                <span className="small muted">{s.lead}</span>
              </span>
              <span aria-hidden="true" className="chev-right">›</span>
            </Link>
          </li>
        ))}
      </ul>
      {hidden.length > 0 && (
        <p className="small muted">More sections appear here as they&apos;re written.</p>
      )}
    </div>
  );
}
