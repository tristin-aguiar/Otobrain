import Link from "next/link";
import SearchBox from "@/components/SearchBox";
import { RecentGuides } from "@/components/GuideClient";
import { UrgencyDotClient as UrgencyDot } from "@/components/UrgencyDotClient";
import { getSessionProfile } from "@/lib/supabase/server";
import { fmtDate } from "@/lib/format";
import { ItemRow } from "@/components/calendar";
import type { CalendarItem } from "@/lib/calendar";
import { EventRow } from "@/components/program-events";
import type { ProgramEvent } from "@/lib/program-events";

export const metadata = { title: "Home" };

export default async function Home() {
  const { supabase, user, profile } = await getSessionProfile();
  const today = new Date().toLocaleDateString("en-CA", { timeZone: "America/Chicago" });
  const [{ data: emergent }, { data: reading }, { data: posts }, { data: todayItems }, { data: todayEvents }] = await Promise.all([
    supabase.from("consult_guides").select("id, slug, title, urgency").eq("urgency", "Emergent").eq("published", true).order("title"),
    supabase.from("chapter_progress").select("chapter_id, status, scheduled_for").eq("user_id", user!.id).in("status", ["Reading", "Scheduled"]).order("scheduled_for"),
    supabase.from("posts").select("slug, title, category, publish_at").eq("status", "published").order("publish_at", { ascending: false }).limit(1),
    supabase.from("calendar_items").select("*").eq("user_id", user!.id).eq("day", today).order("kind").order("id"),
    supabase.from("program_events").select("*").eq("day", today).order("start_time", { nullsFirst: true }),
  ]);
  const due = (reading || []).filter((r: any) => r.status === "Reading" || (r.scheduled_for && r.scheduled_for <= today)).slice(0, 3);
  const chapterIds = due.map((r: any) => r.chapter_id);
  const { data: chapters } = chapterIds.length
    ? await supabase.from("chapters").select("id, number, title, textbook_id, textbooks(short_name)").in("id", chapterIds)
    : { data: [] as any[] };
  const first = (profile?.display_name || "").split(" ")[0];
  const post = posts?.[0];

  return (
    <div className="home">
      <header className="stack" style={{ gap: 12 }}>
        <h1 className="page-title">{first ? `Hi, ${first}` : "Home"}</h1>
        <SearchBox />
      </header>

      <section className="home-block" aria-label="Today on my calendar">
        <h2 className="group-title">Today on my calendar</h2>
        {(todayItems?.length || todayEvents?.length) ? (
          <div className="card" style={{ padding: "6px 16px" }}>
            <ul className="cal-items">
              {((todayEvents || []) as ProgramEvent[]).map((e) => <EventRow key={"e" + e.id} event={e} />)}
              {((todayItems || []) as CalendarItem[]).map((i) => <ItemRow key={i.id} item={i} returnTo="/" />)}
            </ul>
          </div>
        ) : (
          <p className="small muted" style={{ margin: 0 }}>
            Nothing planned today. <Link href={`/calendar?day=${today}&add=1#day`}>Add a case or to-do</Link>.
          </p>
        )}
      </section>

      {!!emergent?.length && (
        <section className="home-block" aria-label="Emergent consult guides">
          <h2 className="group-title">Emergent guides</h2>
          <ul className="list-rows">
            {emergent.map((g: any) => (
              <li key={g.id}>
                <Link href={`/consult-guides/${g.slug}`} className="list-row">
                  <UrgencyDot urgency={g.urgency} />
                  <span className="list-row-title">{g.title}</span>
                  <span className="list-row-meta"><span aria-hidden="true" className="chev-right">›</span></span>
                </Link>
              </li>
            ))}
            <li><Link href="/consult-guides" className="list-row list-row-more">See all consult guides <span aria-hidden="true" className="chev-right">›</span></Link></li>
          </ul>
        </section>
      )}

      <RecentGuides />

      <section className="home-block" aria-label="Today's reading">
        <h2 className="group-title">Today&apos;s reading</h2>
        {chapters && chapters.length > 0 ? (
          <ul className="list-rows">
            {chapters.map((c: any) => (
              <li key={c.id}>
                <Link href={`/curriculum?book=${c.textbook_id}&ch=${c.id}`} className="list-row">
                  <span className="list-row-title">{c.textbooks?.short_name} ch. {c.number} · {c.title}</span>
                  <span className="list-row-meta"><span aria-hidden="true" className="chev-right">›</span></span>
                </Link>
              </li>
            ))}
          </ul>
        ) : (
          <p className="small muted" style={{ margin: 0 }}>
            Nothing scheduled. <Link href="/curriculum">Plan a chapter</Link>.
          </p>
        )}
      </section>

      {post && (
        <section className="home-block" aria-label="This week">
          <h2 className="group-title">This week in Otolaryngology</h2>
          <ul className="list-rows">
            <li>
              <Link href={`/this-week/${post.slug}`} className="list-row">
                <span className="list-row-title">{post.title}</span>
                <span className="list-row-meta">
                  <span className="hide-sm">{post.category}{post.publish_at ? ` · ${fmtDate(post.publish_at)}` : ""}</span>
                  <span aria-hidden="true" className="chev-right">›</span>
                </span>
              </Link>
            </li>
          </ul>
        </section>
      )}
    </div>
  );
}
