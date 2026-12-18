import Link from "next/link";
import { notFound } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";
import { EventForm, EventTag } from "@/components/program-events";
import MaterialUpload from "@/components/MaterialUpload";
import { addLink, deleteEvent, removeMaterial } from "@/lib/program-actions";
import { fmt } from "@/lib/dates";
import { timeRange, type EventMaterial, type ProgramEvent } from "@/lib/program-events";

export const metadata = { title: "Program event" };

export default async function ProgramEventPage({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ edit?: string; error?: string }> }) {
  const [{ id }, sp] = await Promise.all([params, searchParams]);
  const { supabase, isAdmin, profile } = await getSessionProfile();
  const { data } = await supabase.from("program_events").select("*").eq("id", Number(id) || 0).maybeSingle();
  if (!data) notFound();
  const event = data as ProgramEvent;
  const { data: mats } = await supabase.from("program_event_materials").select("*").eq("event_id", event.id).order("kind").order("id");
  const materials = (mats || []) as EventMaterial[];

  // Files are private; each link is a signed URL that lasts an hour.
  const paths = materials.filter((m) => m.file_path).map((m) => m.file_path!);
  const signed = new Map<string, string>();
  if (paths.length) {
    const { data: urls } = await supabase.storage.from("program-materials").createSignedUrls(paths, 3600);
    for (const u of urls || []) if (u.path && u.signedUrl) signed.set(u.path, u.signedUrl);
  }
  const editing = isAdmin && sp.edit === "1";
  const when = timeRange(event);
  const articles = materials.filter((m) => m.kind === "article");
  const others = materials.filter((m) => m.kind !== "article");

  const Remove = ({ m }: { m: EventMaterial }) =>
    isAdmin ? (
      <form action={removeMaterial.bind(null, event.id, m.id)}>
        <button type="submit" className="btn btn-sm" aria-label={`Remove ${m.title}`}>Remove</button>
      </form>
    ) : null;

  return (
    <div className="home" style={{ maxWidth: 760 }}>
      <div className="between" style={{ alignItems: "center" }}>
        <Link href={`/calendar?day=${event.day}#day`} className="small" style={{ minHeight: 44, display: "inline-flex", alignItems: "center" }}>← {fmt(event.day, { weekday: "long", month: "short", day: "numeric" })}</Link>
        {isAdmin && !editing && <Link className="btn btn-sm" href={`/calendar/event/${event.id}?edit=1`}>Edit event</Link>}
      </div>

      <header className="stack" style={{ gap: 8 }}>
        <div className="row">
          <EventTag kind={event.kind} />
          <span className="tag tag-shared">{event.program ? `Shared with ${event.program}` : "Shared with everyone"}</span>
        </div>
        <h1 className="page-title" style={{ fontSize: 30 }}>{event.title}</h1>
        <p className="lead">{[fmt(event.day, { weekday: "long", month: "long", day: "numeric", year: "numeric" }), when, event.location].filter(Boolean).join(" · ")}</p>
      </header>

      {editing ? (
        <section className="card">
          <EventForm event={event} day={event.day} program={profile?.program ?? null} />
          <form action={deleteEvent.bind(null, event.id, event.day)} className="row" style={{ borderTop: "1px solid var(--line)", paddingTop: 12 }}>
            <label className="check" style={{ fontSize: 13 }}><input type="checkbox" required /> Yes, delete this event and its materials for everyone</label>
            <button className="btn btn-danger btn-sm" type="submit">Delete</button>
          </form>
        </section>
      ) : (
        event.details && (
          <section className="card">
            <h2>Details</h2>
            <p style={{ margin: 0, whiteSpace: "pre-line", fontSize: 15, lineHeight: 1.6 }}>{event.details}</p>
          </section>
        )
      )}

      <section id="materials" className="stack" style={{ gap: 20, scrollMarginTop: 80 }} aria-label="Materials">
        <h2 style={{ fontSize: 20, fontWeight: 600 }}>Materials</h2>

        {articles.length > 0 && (
          <div className="home-block">
            <h3 className="group-title">{event.kind === "journal_club" ? "Journal club articles" : "Articles"}</h3>
            <ul className="list-rows">
              {articles.map((m) => (
                <li key={m.id} className="list-row">
                  <span className="stack" style={{ gap: 2, flex: 1, minWidth: 0 }}>
                    {m.url ? <a href={m.url} target="_blank" rel="noreferrer" className="list-row-title">{m.title}</a> : <span className="list-row-title">{m.title}</span>}
                    {m.citation && <span className="small muted">{m.citation}</span>}
                  </span>
                  <Remove m={m} />
                </li>
              ))}
            </ul>
          </div>
        )}

        {others.length > 0 && (
          <div className="home-block">
            <h3 className="group-title">Slides, handouts and links</h3>
            <ul className="list-rows">
              {others.map((m) => {
                const href = m.kind === "file" ? signed.get(m.file_path!) : m.url;
                return (
                  <li key={m.id} className="list-row">
                    <span className="stack" style={{ gap: 2, flex: 1, minWidth: 0 }}>
                      {href ? <a href={href} target="_blank" rel="noreferrer" className="list-row-title">{m.title}</a> : <span className="list-row-title">{m.title}</span>}
                      {m.kind === "file" && m.file_name && m.file_name !== m.title && <span className="small muted">{m.file_name}</span>}
                    </span>
                    <Remove m={m} />
                  </li>
                );
              })}
            </ul>
          </div>
        )}

        {materials.length === 0 && (
          <div className="empty">{isAdmin ? "No materials yet. Upload slides or handouts, or add links and articles below." : "No materials have been shared for this event yet."}</div>
        )}

        {isAdmin && (
          <div className="card stack" style={{ gap: 18 }}>
            <div className="stack" style={{ gap: 4 }}>
              <h3 style={{ fontSize: 16, fontWeight: 600 }}>Add materials</h3>
              <p className="small muted" style={{ margin: 0 }}>Everyone who can see this event can open these. No patient identifiers in slides or files.</p>
            </div>
            <MaterialUpload eventId={event.id} />
            {sp.error === "link" && <div className="warn">That doesn&apos;t look like a web address. Paste the full link.</div>}
            {sp.error === "title" && <div className="warn">Give the article a title or a link.</div>}
            <form action={addLink.bind(null, event.id)} className="stack" style={{ gap: 10, borderTop: "1px solid var(--line)", paddingTop: 16 }}>
              <div className="cal-form-row">
                <label className="field" style={{ flex: "1 1 140px" }}>
                  Add a
                  <select name="kind" defaultValue={event.kind === "journal_club" ? "article" : "link"}>
                    <option value="article">Article</option>
                    <option value="link">Link or video</option>
                  </select>
                </label>
                <label className="field" style={{ flex: "3 1 260px" }}>
                  Title
                  <input name="title" maxLength={300} placeholder="Article title, or a name for the link" />
                </label>
              </div>
              <label className="field">
                Link
                <input name="url" type="url" placeholder="https://pubmed.ncbi.nlm.nih.gov/… or a video link" />
              </label>
              <label className="field">
                Citation (articles)
                <input name="citation" maxLength={500} placeholder="Authors. Journal. Year;Volume:Pages" />
              </label>
              <button type="submit" className="btn" style={{ alignSelf: "flex-start" }}>Add</button>
            </form>
          </div>
        )}
      </section>
    </div>
  );
}
