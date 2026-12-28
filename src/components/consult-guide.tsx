import Link from "next/link";
import { notFound } from "next/navigation";
import Notes from "@/components/Notes";
import RichText from "@/components/RichText";
import Checklist from "@/components/Checklist";
import OpenOnHash from "@/components/OpenOnHash";
import { getSessionProfile } from "@/lib/supabase/server";
import { GUIDE_SPEC_LABELS, SUBSPECIALTY_CLASS, TAG_CLASS } from "@/lib/library";
import { fmtDate } from "@/lib/format";
import { GuideClientHelpers } from "@/components/GuideClient";

// Consult guide page, built for a phone in the ED: one column, red flags and
// the algorithm open, everything else collapsed, and a Quick view.

const box: React.CSSProperties = { background: "var(--surface)", border: "1px solid var(--border)", borderRadius: 12 };

function Section({ id, title, open, children, empty }: { id: string; title: string; open?: boolean; children: React.ReactNode; empty: boolean }) {
  if (empty) return null;
  return (
    <details id={id} open={open} style={box} className="guide-section">
      <summary style={{ listStyle: "none", cursor: "pointer", minHeight: 56, padding: "0 20px", display: "flex", alignItems: "center", justifyContent: "space-between", gap: 12, fontSize: 17, fontWeight: 600 }}>
        {title}
        <span aria-hidden="true" className="chev" style={{ fontSize: 20, color: "var(--muted)", transition: "transform .15s" }}>›</span>
      </summary>
      {children}
    </details>
  );
}

const Body = ({ lines, sourceAnchors }: { lines: string[] | string | null; sourceAnchors?: boolean }) => (
  <div style={{ padding: "0 20px 18px" }}><RichText lines={lines} citations sourceAnchors={sourceAnchors} /></div>
);

export async function ConsultGuideEntry({ slug, quick }: { slug: string; quick: boolean }) {
  const { supabase, isAdmin } = await getSessionProfile();
  const { data: g } = await supabase.from("consult_guides").select("*").eq("slug", slug).maybeSingle();
  if (!g) notFound();
  const subsite = g.subsite_id ? (await supabase.from("subsites").select("name").eq("id", g.subsite_id).maybeSingle()).data?.name : null;
  const base = `/consult-guides/${g.slug}`;
  const has = (v: any) => (Array.isArray(v) ? v.length > 0 : !!(v && String(v).trim()));

  return (
    <div style={{ width: "100%", maxWidth: 760, margin: "0 auto", display: "flex", flexDirection: "column", gap: 12 }}>
      <GuideClientHelpers slug={g.slug} title={g.title} urgency={g.urgency} />
      <OpenOnHash prefix="src-" />
      <style>{`.guide-section[open] > summary .chev{transform:rotate(90deg)} .guide-section > summary::-webkit-details-marker{display:none}`}</style>
      <div className="between" style={{ alignItems: "center" }}>
        <Link href="/consult-guides" className="small" style={{ minHeight: 44, display: "inline-flex", alignItems: "center" }}>← All consult guides</Link>
        {isAdmin && <Link className="btn btn-sm" href={`${base}/edit`}>Edit</Link>}
      </div>

      <header className="stack" style={{ gap: 8 }}>
        <div className="row">
          {g.subspecialty && <span className={"tag " + (SUBSPECIALTY_CLASS[g.subspecialty] || "tag-plain")}>{GUIDE_SPEC_LABELS[g.subspecialty] ?? g.subspecialty}</span>}
          <span className={"tag " + (TAG_CLASS[g.urgency] || "tag-plain")}>{g.urgency}</span>
          {subsite && <span className="tag tag-plain">{subsite}</span>}
          {!g.published && <span className="tag tag-draft">Draft · only you can see this</span>}
          {g.reviewed_at && <span className="small muted">Reviewed {fmtDate(g.reviewed_at)}</span>}
        </div>
        <h1 className="page-title" style={{ fontSize: 30 }}>{g.title}</h1>
      </header>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 4, padding: 4, background: "var(--tabs)", borderRadius: 12 }} role="tablist" aria-label="View">
        <Link role="tab" aria-selected={!quick} href={base} className="btn" style={!quick ? { minHeight: 48 } : { minHeight: 48, background: "transparent", border: 0, color: "var(--muted2)" }}>Full guide</Link>
        <Link role="tab" aria-selected={quick} href={`${base}?d=quick`} className="btn" style={quick ? { minHeight: 48 } : { minHeight: 48, background: "transparent", border: 0, color: "var(--muted2)" }}>Quick view</Link>
      </div>

      <Section id="abbreviations" title="Abbreviations and keywords" empty={!has(g.abbreviations)}>
        <Body lines={g.abbreviations} />
      </Section>

      {has(g.clinical_considerations) && (
        <section id="glance" style={{ ...box, padding: "14px 20px" }} aria-label="Clinical considerations at a glance">
          <h2 className="muted" style={{ fontSize: 13, fontWeight: 600 }}>Clinical considerations at a glance</h2>
          <div style={{ marginTop: 6 }}><RichText lines={g.clinical_considerations} citations /></div>
        </section>
      )}

      <nav className="jumpbar" aria-label="Sections of this guide">
        {[
          ["glance", "At a glance", g.clinical_considerations],
          ["red-flags", "Red flags", g.red_flags],
          ["call-attending", "Call attending", g.call_attending],
          ...(!quick ? [["history", "History", g.focused_history], ["exam", "Exam", g.focused_exam], ["workup", "Workup", g.workup], ["differential", "Differential", g.differential]] : []),
          ["initial", "Management", g.initial_management],
          ["escalation", "Escalation", g.escalation_management],
          ["disposition", "Disposition", g.disposition],
          ...(!quick ? [["pearls", "Pearls", g.pearls_pitfalls]] : []),
          ["references", "References", g.deeper_reading],
        ].filter(([, , v]) => has(v)).map(([id, label]) => (
          <a key={id as string} href={`#${id}`}>{label as string}</a>
        ))}
      </nav>


      {has(g.consult_question) && (
        <section id="question" style={{ ...box, padding: "14px 20px" }} aria-label="Consult question">
          <h2 className="muted" style={{ fontSize: 13, fontWeight: 600 }}>1. Consult question</h2>
          <div style={{ marginTop: 6 }}><RichText lines={g.consult_question} size={17} citations /></div>
        </section>
      )}

      {has(g.red_flags) && (
        <section id="red-flags" className="danger" aria-label="Triage and red flags" style={{ padding: "16px 20px" }}>
          <h2 style={{ fontSize: 17 }}>2. Triage and red flags</h2>
          <div style={{ color: "var(--danger-ink)" }}><RichText lines={g.red_flags} citations /></div>
        </section>
      )}

      {has(g.call_attending) && (
        <section id="call-attending" className="call-box" aria-label="When to call the attending">
          <h2>10. When to call the attending</h2>
          <RichText lines={g.call_attending} citations />
        </section>
      )}

      {!quick && (
        <>
          <Section id="history" title="3. Focused history" empty={!has(g.focused_history)}><Body lines={g.focused_history} /></Section>
          <Section id="exam" title="4. Focused exam" empty={!has(g.focused_exam)}><Body lines={g.focused_exam} /></Section>
          <Section id="workup" title="5. Workup" empty={!has(g.workup)}><Body lines={g.workup} /></Section>
          <Section id="differential" title="6. Differential diagnosis" empty={!has(g.differential)}><Body lines={g.differential} /></Section>
        </>
      )}

      <Section id="initial" title="7. Initial management" open empty={!has(g.initial_management)}>
        <Body lines={g.initial_management} />
      </Section>
      <Section id="escalation" title="8. Definitive / escalation management" open={quick} empty={!has(g.escalation_management) && !has(g.linked_procedures)}>
        <Body lines={g.escalation_management} />
        {has(g.linked_procedures) && (
          <div className="row" style={{ padding: "0 20px 16px" }}>
            <span className="small muted">Procedures:</span>
            {g.linked_procedures.map((p: string) => <span key={p} className="pill" style={{ minHeight: 34 }}>{p}</span>)}
          </div>
        )}
      </Section>
      <Section id="disposition" title="9. Disposition and follow-up" open={quick} empty={!has(g.disposition)}><Body lines={g.disposition} /></Section>

      {!quick && (
        <Section id="pearls" title="11. Pearls and pitfalls" empty={!has(g.pearls_pitfalls)}><Body lines={g.pearls_pitfalls} /></Section>
      )}
      <Section id="references" title="12. Key references" empty={!has(g.deeper_reading)}><Body lines={g.deeper_reading} sourceAnchors /></Section>
      {!quick && (
        <Notes itemType="consult_guide" itemId={g.id} path={base} label="My notes" placeholder="How my attendings handle this, what I learned the hard way…" />
      )}

      {has(g.bring) && (
        <section aria-label="Recommended equipment" style={{ ...box, padding: "16px 20px" }}>
          <h2 style={{ fontSize: 17, fontWeight: 600, marginBottom: 6 }}>Recommended equipment</h2>
          <Checklist items={g.bring} storageKey={`equipment:${g.slug}`} large />
        </section>
      )}
    </div>
  );
}
