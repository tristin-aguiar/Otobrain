import Link from "next/link";
import { getSessionProfile } from "@/lib/supabase/server";

export type Source = {
  n: number; key: string; label: string; url: string; kind: string;
  // Optional detail for journal references.
  authors?: string; title?: string; journal?: string; year?: number; doi?: string; pmid?: string;
  design?: string; level?: string; key_article?: boolean;
};
export type VLine = { where: string; text: string; status: "supported" | "confirmed" | "needs_review" | "uncited"; score?: number; source?: string; evidence?: string };
export type Verification = { checked_at?: string; method?: string; counts?: Record<string, number>; lines?: VLine[] };

// Numbered sources used to verify the entry, then textbook chapters for further reading.
export async function SourcesCard({ sources, further, bare }: { sources: Source[]; further: number[]; bare?: boolean }) {
  const { supabase } = await getSessionProfile();
  const { data: chapters } = further.length
    ? await supabase.from("chapters").select("id, number, title, textbooks(short_name)").in("id", further)
    : { data: [] };
  const Wrap = ({ children }: { children: React.ReactNode }) =>
    bare ? <>{children}</> : <section className="card" id="sources"><h2>References and citations</h2>{children}</section>;
  return (
    <Wrap>
      {sources.some((s) => s.level) && (
        <p className="small muted" style={{ margin: 0 }}>
          Evidence level uses the Oxford CEBM scale: 1 systematic review of randomized trials, 2 randomized trial, 3 cohort study or review of them, 4 case series, 5 expert or narrative review. ★ marks the key articles.
        </p>
      )}
      {sources.length ? (
        <ol style={{ paddingLeft: 22 }}>
          {sources.map((s) => (
            <li key={s.n} id={`src-${s.n}`} style={{ marginBottom: 4 }}>
              {s.key_article && <span aria-label="Key article">★ </span>}
              {s.title ? (
                <>{s.authors}. {s.title}. <em>{s.journal}</em>. {s.year}.{s.doi && <> doi:{s.doi}.</>}</>
              ) : s.label}{" "}
              <a href={s.url} target="_blank" rel="noreferrer">Open</a>
              {(s.design || s.level) && (
                <span className="muted"> · {s.design}{s.level && <> · <span className="tag" style={{ fontSize: 11 }}>{/^\d/.test(s.level) ? `Level ${s.level}` : s.level}</span></>}</span>
              )}
              {!s.design && !s.level && <span className="muted"> · {s.kind}</span>}
            </li>
          ))}
        </ol>
      ) : <p className="small muted" style={{ margin: 0 }}>No sources listed yet.</p>}
      {(chapters || []).length > 0 && (
        <>
          <h3 style={{ marginTop: 6 }}>Further reading (textbook chapters, not used to verify)</h3>
          <ul>
            {(chapters || []).map((c: any) => (
              <li key={c.id}><Link href="/curriculum">{c.textbooks?.short_name} ch. {c.number}: {c.title}</Link></li>
            ))}
          </ul>
        </>
      )}
    </Wrap>
  );
}

const STATUS_LABEL: Record<VLine["status"], string> = {
  supported: "Matched", confirmed: "Confirmed", needs_review: "Check", uncited: "No source",
};

// Admin view of the source check: every cited line, its best supporting
// passage and whether it still needs a person to confirm it.
export function SourceCheck({ v, sources }: { v: Verification; sources: Source[] }) {
  const lines = v.lines || [];
  const keyToN = new Map(sources.map((s) => [s.key, s.n]));
  const order = { needs_review: 0, uncited: 1, confirmed: 2, supported: 3 } as const;
  const sorted = [...lines].sort((a, b) => order[a.status] - order[b.status]);
  const c = v.counts || {};
  return (
    <section className="card">
      <h2>Source check</h2>
      <p className="small muted" style={{ margin: 0 }}>
        Checked {v.checked_at || "—"}. {v.method} Matched: {c.supported ?? 0} · confirmed by hand: {c.confirmed ?? 0} · needs your check: {c.needs_review ?? 0} · no source: {c.uncited ?? 0}.
      </p>
      <div style={{ overflowX: "auto" }}>
        <table className="data" style={{ minWidth: 560 }}>
          <thead><tr><th scope="col">Status</th><th scope="col">Line</th><th scope="col">Closest passage in the source</th></tr></thead>
          <tbody>
            {sorted.map((l, i) => (
              <tr key={i}>
                <td><span className={"vstatus " + l.status}>{STATUS_LABEL[l.status]}{l.score != null && l.status !== "confirmed" ? ` ${l.score}` : ""}</span></td>
                <td style={{ fontSize: 13 }}><span className="muted small">{l.where.replace(/#(\d+)$/, (_, n) => ` · ${Number(n) + 1}`)}</span><br />{l.text}</td>
                <td style={{ fontSize: 13, color: "var(--muted2)" }}>
                  {l.source && <span className="small">[{keyToN.get(l.source) ?? "?"}] </span>}
                  {l.evidence || (l.status === "uncited" ? "Textbook teaching with no cited source; confirm or remove." : "")}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
