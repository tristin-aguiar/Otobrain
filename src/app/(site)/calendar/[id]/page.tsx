import Link from "next/link";
import { notFound } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";
import { ItemForm, KindTag } from "@/components/calendar";
import { UrgencyDotClient as UrgencyDot } from "@/components/UrgencyDotClient";
import { addResource, deleteItem, removeResource } from "@/lib/calendar-actions";
import { fmt } from "@/lib/dates";
import type { CalendarItem } from "@/lib/calendar";
import { EVENT_LABEL, timeRange, type ProgramEvent } from "@/lib/program-events";

export const metadata = { title: "Calendar entry" };

type Hit = { kind: string; slug: string; title: string; detail: string | null; rank: number };

// Words that describe the case rather than the procedure; they make poor search terms.
const SKIP = new Set(["revision", "primary", "left", "right", "bilateral", "with", "and", "the", "for", "case", "possible", "redo", "partial", "total"]);

const keywords = (title: string) =>
  Array.from(new Set(title.toLowerCase().replace(/[^a-z0-9\s-]/g, " ").split(/\s+/).filter((w) => w.length >= 3 && !SKIP.has(w)))).slice(0, 4);

// Program didactics, grand rounds and journal clubs whose title, details or
// materials mention the case. Row-level security limits these to the user's program.
async function programMatches(supabase: any, title: string): Promise<ProgramEvent[]> {
  const words = keywords(title);
  if (!words.length) return [];
  const ev = words.map((w) => `title.ilike.%${w}%,details.ilike.%${w}%`).join(",");
  const mat = words.map((w) => `title.ilike.%${w}%,citation.ilike.%${w}%`).join(",");
  const [{ data: a }, { data: m }] = await Promise.all([
    supabase.from("program_events").select("*").or(ev).order("day", { ascending: false }).limit(20),
    supabase.from("program_event_materials").select("event_id").or(mat).limit(40),
  ]);
  const found = new Map<number, ProgramEvent>(((a || []) as ProgramEvent[]).map((e) => [e.id, e]));
  const extra = ((m || []) as { event_id: number }[]).map((x) => x.event_id).filter((id) => !found.has(id));
  if (extra.length) {
    const { data: b } = await supabase.from("program_events").select("*").in("id", Array.from(new Set(extra)));
    for (const e of (b || []) as ProgramEvent[]) found.set(e.id, e);
  }
  return Array.from(found.values()).sort((x, y) => (x.day < y.day ? 1 : -1)).slice(0, 8);
}

async function readUp(supabase: any, title: string): Promise<Hit[]> {
  const words = keywords(title);
  const terms = [title.trim(), ...words];
  const seen = new Map<string, Hit & { score: number }>();
  for (const [i, t] of terms.entries()) {
    const { data } = await supabase.rpc("search_site", { q: t });
    for (const h of (data || []) as Hit[]) {
      const key = h.kind + h.slug;
      const prev = seen.get(key);
      const score = (i === 0 ? 10 : 3) - h.rank;
      seen.set(key, prev ? { ...prev, score: prev.score + score } : { ...h, score });
    }
  }
  return Array.from(seen.values()).sort((a, b) => b.score - a.score);
}

const GROUPS = [
  { kinds: ["consult-guides"], label: "Consult guides" },
  { kinds: ["curriculum"], label: "Textbook chapters" },
  { kinds: ["this-week"], label: "Didactics, grand rounds and posts" },
  { kinds: ["pathology", "radiology", "basic-science"], label: "Library" },
];
const href = (h: Hit) => {
  if (h.kind !== "curriculum") return `/${h.kind}/${h.slug}`;
  const [book, ch] = h.slug.split("-");
  return `/curriculum?book=${book}&ch=${ch}`;
};

export default async function CalendarItemPage({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ edit?: string; error?: string }> }) {
  const [{ id }, sp] = await Promise.all([params, searchParams]);
  const { supabase, user } = await getSessionProfile();
  const { data } = await supabase.from("calendar_items").select("*").eq("id", Number(id) || 0).eq("user_id", user!.id).maybeSingle();
  if (!data) notFound();
  const item = data as CalendarItem;
  const editing = sp.edit === "1";
  const [hits, program] = item.kind === "case" ? await Promise.all([readUp(supabase, item.title), programMatches(supabase, item.title)]) : [[], []];

  return (
    <div className="home" style={{ maxWidth: 760 }}>
      <div className="between" style={{ alignItems: "center" }}>
        <Link href={`/calendar?day=${item.day}#day`} className="small" style={{ minHeight: 44, display: "inline-flex", alignItems: "center" }}>← {fmt(item.day, { weekday: "long", month: "short", day: "numeric" })}</Link>
        {!editing && <Link className="btn btn-sm" href={`/calendar/${item.id}?edit=1`}>Edit</Link>}
      </div>

      <header className="stack" style={{ gap: 8 }}>
        <div className="row">
          <KindTag kind={item.kind} />
          {item.side && <span className="tag tag-plain">{item.side}</span>}
          {item.attending && <span className="tag tag-plain">Attending {item.attending}</span>}
          {item.start_time && <span className="tag tag-plain">{timeRange(item)}</span>}
          <span className="tag tag-private">Only you can see this</span>
        </div>
        <h1 className={"page-title" + (item.done ? " done-text" : "")} style={{ fontSize: 30 }}>{item.title}</h1>
      </header>

      {editing ? (
        <section className="card">
          <ItemForm item={item} day={item.day} returnTo={`/calendar/${item.id}`} />
          <form action={deleteItem.bind(null, item.id, item.day)} className="row" style={{ borderTop: "1px solid var(--line)", paddingTop: 12 }}>
            <label className="check" style={{ fontSize: 13 }}><input type="checkbox" required /> Yes, delete this entry</label>
            <button className="btn btn-danger btn-sm" type="submit">Delete</button>
          </form>
        </section>
      ) : (
        item.details && (
          <section className="card">
            <h2>Notes</h2>
            <p style={{ margin: 0, whiteSpace: "pre-line", fontSize: 15, lineHeight: 1.6 }}>{item.details}</p>
          </section>
        )
      )}

      {item.kind === "case" && (
        <section id="read-up" className="stack" style={{ gap: 20, scrollMarginTop: 80 }} aria-label="Read up for this case">
          <div className="stack" style={{ gap: 4 }}>
            <h2 style={{ fontSize: 20, fontWeight: 600 }}>Read up for this case</h2>
            <p className="small muted" style={{ margin: 0 }}>Matched to &ldquo;{item.title}&rdquo; from the library, textbook chapters and past didactics. Add your own videos and links below.</p>
          </div>

          {program.length > 0 && (
            <div className="home-block">
              <h3 className="group-title">Program didactics, grand rounds and journal club</h3>
              <ul className="list-rows">
                {program.map((e) => (
                  <li key={e.id}>
                    <Link href={`/calendar/event/${e.id}#materials`} className="list-row">
                      <span className="cal-kind cal-kind-program">{EVENT_LABEL[e.kind]}</span>
                      <span className="list-row-title">{e.title}</span>
                      <span className="list-row-meta">
                        <span className="hide-sm">{fmt(e.day, { month: "short", day: "numeric", year: "numeric" })}</span>
                        <span aria-hidden="true" className="chev-right">›</span>
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {GROUPS.map((g) => {
            const list = hits.filter((h) => g.kinds.includes(h.kind)).slice(0, 6);
            if (!list.length) return null;
            return (
              <div key={g.label} className="home-block">
                <h3 className="group-title">{g.label}</h3>
                <ul className="list-rows">
                  {list.map((h) => (
                    <li key={h.kind + h.slug}>
                      <Link href={href(h)} className="list-row">
                        {h.kind === "consult-guides" && <UrgencyDot urgency={h.detail} />}
                        <span className="list-row-title">{h.title}</span>
                        <span className="list-row-meta">
                          {h.kind !== "consult-guides" && h.detail && <span className="hide-sm">{h.detail}</span>}
                          <span aria-hidden="true" className="chev-right">›</span>
                        </span>
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
            );
          })}
          {hits.length === 0 && program.length === 0 && (
            <div className="empty">
              Nothing in the library matches &ldquo;{item.title}&rdquo; yet. Try <Link href={`/search?q=${encodeURIComponent(item.title)}`}>a broader search</Link>, or add your own links below.
            </div>
          )}

          <div className="home-block">
            <h3 className="group-title">My videos and links</h3>
            {item.resources.length > 0 && (
              <ul className="list-rows" style={{ marginBottom: 12 }}>
                {item.resources.map((r, i) => (
                  <li key={i} className="list-row">
                    <a href={r.url} target="_blank" rel="noreferrer" className="list-row-title">{r.label}</a>
                    <form action={removeResource.bind(null, item.id, i)}>
                      <button type="submit" className="btn btn-sm" aria-label={`Remove ${r.label}`}>Remove</button>
                    </form>
                  </li>
                ))}
              </ul>
            )}
            {sp.error === "link" && <div className="warn" style={{ marginBottom: 8 }}>That doesn&apos;t look like a web address. Paste the full link.</div>}
            <form action={addResource.bind(null, item.id)} className="cal-form-row">
              <label className="field" style={{ flex: "2 1 220px" }}>
                Link
                <input name="url" type="url" required placeholder="https://www.youtube.com/…" />
              </label>
              <label className="field" style={{ flex: "1 1 160px" }}>
                Name (optional)
                <input name="label" maxLength={120} placeholder="e.g. Frontal sinusotomy video" />
              </label>
              <button type="submit" className="btn" style={{ alignSelf: "flex-end" }}>Add link</button>
            </form>
          </div>
        </section>
      )}
    </div>
  );
}
