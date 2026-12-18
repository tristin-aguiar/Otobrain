import Link from "next/link";
import SearchBox from "@/components/SearchBox";
import { UrgencyDotClient as UrgencyDot } from "@/components/UrgencyDotClient";
import { getSessionProfile } from "@/lib/supabase/server";

export const metadata = { title: "Search" };

type Hit = { kind: string; slug: string; title: string; detail: string | null; rank: number };

const GROUPS: { kind: string; label: string }[] = [
  { kind: "consult-guides", label: "Consult guides" },
  { kind: "pathology", label: "Pathology" },
  { kind: "radiology", label: "Radiology" },
  { kind: "basic-science", label: "Basic science" },
  { kind: "curriculum", label: "Textbook chapters" },
  { kind: "this-week", label: "This week in Otolaryngology" },
];

const href = (h: Hit) => {
  if (h.kind !== "curriculum") return `/${h.kind}/${h.slug}`;
  const [book, ch] = h.slug.split("-");
  return `/curriculum?book=${book}&ch=${ch}`;
};

export default async function SearchPage({ searchParams }: { searchParams: Promise<{ q?: string }> }) {
  const q = ((await searchParams).q || "").trim().slice(0, 100);
  const { supabase } = await getSessionProfile();
  let hits: Hit[] = [];
  let failed = false;
  if (q.length >= 2) {
    const { data, error } = await supabase.rpc("search_site", { q });
    hits = (data || []) as Hit[];
    failed = !!error;
  }
  return (
    <div className="home">
      <header className="stack" style={{ gap: 12 }}>
        <h1 className="page-title">Search</h1>
        <SearchBox defaultValue={q} autoFocus={!q} />
      </header>
      {q.length > 0 && q.length < 2 && <p className="small muted">Type at least two letters.</p>}
      {failed && <div className="warn">Search isn&apos;t available right now. Try again in a minute.</div>}
      {q.length >= 2 && !failed && hits.length === 0 && <div className="empty">Nothing found for &ldquo;{q}&rdquo;.</div>}
      {GROUPS.map((g) => {
        const items = hits.filter((h) => h.kind === g.kind);
        if (!items.length) return null;
        return (
          <section key={g.kind} className="home-block" aria-label={g.label}>
            <h2 className="group-title">{g.label} <span className="muted">{items.length}</span></h2>
            <ul className="list-rows">
              {items.map((h) => (
                <li key={h.kind + h.slug}>
                  <Link href={href(h)} className="list-row">
                    {h.kind === "consult-guides" && <UrgencyDot urgency={h.detail} />}
                    <span className="list-row-title">{h.title}</span>
                    <span className="list-row-meta">
                      {h.kind !== "consult-guides" && h.detail && <span>{h.detail}</span>}
                      <span aria-hidden="true" className="chev-right">›</span>
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          </section>
        );
      })}
    </div>
  );
}
