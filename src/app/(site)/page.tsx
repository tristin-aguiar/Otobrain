import Link from "next/link";
import SearchBox from "@/components/SearchBox";
import { RecentGuides } from "@/components/GuideClient";
import { UrgencyDotClient as UrgencyDot } from "@/components/UrgencyDotClient";
import MiniCalendar, { type MiniChip } from "@/components/MiniCalendar";
import { getSessionProfile } from "@/lib/supabase/server";
import { addDays, addMonths, fmt, monthGrid, startOfWeek, todayISO } from "@/lib/dates";
import { ItemRow } from "@/components/calendar";
import { byTime, type CalendarItem } from "@/lib/calendar";
import { EventRow } from "@/components/program-events";
import type { ProgramEvent } from "@/lib/program-events";
import { CAT_CLASS, NAME } from "@/components/posts";

export const metadata = { title: "Home" };

type SP = { m?: string; big?: string };

const readMins = (body: string) => Math.max(1, Math.round((body || "").split(/\s+/).length / 220));
const excerpt = (p: any) => {
  if (p.takeaways?.[0]) return p.takeaways[0];
  const text = (p.body || "").replace(/[#*\[\]>_`]/g, "").replace(/\s+/g, " ").trim();
  return text.length > 200 ? text.slice(0, 200) + "…" : text;
};

export default async function Home({ searchParams }: { searchParams: Promise<SP> }) {
  const sp = await searchParams;
  const { supabase, user, profile } = await getSessionProfile();
  const today = todayISO();
  const weekStart = startOfWeek(today);
  const weekEnd = addDays(weekStart, 6);
  const month = sp.m && /^\d{4}-\d{2}$/.test(sp.m) ? sp.m + "-01" : today.slice(0, 8) + "01";
  const weeks = monthGrid(month);
  const gridFrom = weeks[0][0];
  const gridTo = weeks[weeks.length - 1][6];

  const [
    { data: emergent }, { data: reading }, { data: posts }, { data: todayItems }, { data: todayEvents },
    { data: monthItems }, { data: monthEvents }, { data: weekItems }, { count: weekEventCount },
  ] = await Promise.all([
    supabase.from("consult_guides").select("id, slug, title, urgency").eq("urgency", "Emergent").eq("published", true).order("title"),
    supabase.from("chapter_progress").select("chapter_id, status, scheduled_for").eq("user_id", user!.id).in("status", ["Reading", "Scheduled"]).order("scheduled_for"),
    supabase.from("posts").select("slug, title, category, publish_at, pinned, body, takeaways, source, author_name").eq("status", "published").or(`publish_at.is.null,publish_at.lte.${new Date().toISOString()}`).order("publish_at", { ascending: false, nullsFirst: false }).limit(30),
    supabase.from("calendar_items").select("*").eq("user_id", user!.id).eq("day", today).order("start_time", { nullsFirst: true }).order("kind").order("id"),
    supabase.from("program_events").select("*").eq("day", today).order("start_time", { nullsFirst: true }),
    supabase.from("calendar_items").select("id, kind, day, title, done").eq("user_id", user!.id).gte("day", gridFrom).lte("day", gridTo).order("day").order("kind").order("id"),
    supabase.from("program_events").select("id, day, title, start_time").gte("day", gridFrom).lte("day", gridTo).order("day").order("start_time", { nullsFirst: true }),
    supabase.from("calendar_items").select("kind, done").eq("user_id", user!.id).gte("day", weekStart).lte("day", weekEnd),
    supabase.from("program_events").select("id", { count: "exact", head: true }).gte("day", weekStart).lte("day", weekEnd),
  ]);

  const due = (reading || []).filter((r: any) => r.status === "Reading" || (r.scheduled_for && r.scheduled_for <= today)).slice(0, 3);
  const chapterIds = due.map((r: any) => r.chapter_id);
  const { data: chapters } = chapterIds.length
    ? await supabase.from("chapters").select("id, number, title, textbook_id, textbooks(short_name)").in("id", chapterIds)
    : { data: [] as any[] };
  const first = (profile?.display_name || "").split(" ")[0];

  // Mini calendar: program events first, then the user's own entries.
  const chips: Record<string, MiniChip[]> = {};
  const push = (d: string, c: MiniChip) => (chips[d] ||= []).push(c);
  for (const e of monthEvents || []) push(e.day, { key: "e" + e.id, title: e.title, cls: "cal-kind-program" });
  for (const i of monthItems || []) push(i.day, { key: "i" + i.id, title: i.title, cls: "cal-kind-" + i.kind + (i.done ? " done-text" : "") });
  const monthHref = (iso: string) => (iso.slice(0, 7) === today.slice(0, 7) ? "/" : `/?m=${iso.slice(0, 7)}`);

  // This week in review: the week's posts (or the latest one), plus the user's own week.
  const all = (posts || []) as any[];
  const thisWeek = all.filter((p) => p.publish_at && p.publish_at.slice(0, 10) >= weekStart);
  const feature = thisWeek.find((p) => p.pinned) || thisWeek[0] || all.find((p) => p.pinned) || all[0];
  const others = thisWeek.filter((p) => p !== feature && p.category !== "Motivation").slice(0, 4);
  const didactics = all.find((p) => p.category === "Weekly didactics");
  const quote = all.find((p) => p.category === "Motivation" && p.takeaways?.[0]);
  const wk = (weekItems || []) as { kind: string; done: boolean }[];
  const cases = wk.filter((i) => i.kind === "case").length;
  const todos = wk.filter((i) => i.kind === "todo");
  const todosDone = todos.filter((i) => i.done).length;
  const weekLabel = `${fmt(weekStart, { month: "short", day: "numeric" })} – ${fmt(weekEnd, weekStart.slice(5, 7) === weekEnd.slice(5, 7) ? { day: "numeric" } : { month: "short", day: "numeric" })}`;

  return (
    <div className="home home-wide">
      <header className="stack" style={{ gap: 12, maxWidth: 720 }}>
        <h1 className="page-title">{first ? `Hi, ${first}` : "Home"}</h1>
        <SearchBox />
      </header>

      <div className="home-grid">
        <div className="home-side">
          <MiniCalendar
            title={fmt(month, { month: "long", year: "numeric" })}
            month={month.slice(0, 7)}
            today={today}
            weeks={weeks}
            chips={chips}
            prevHref={monthHref(addMonths(month, -1))}
            nextHref={monthHref(addMonths(month, 1))}
            todayHref="/"
            startExpanded={sp.big === "1"}
          />

          <section className="home-block" aria-label="Today on my calendar">
            <div className="between" style={{ alignItems: "baseline" }}>
              <h2 className="group-title">Today · {fmt(today, { weekday: "long", month: "short", day: "numeric" })}</h2>
              <Link href={`/calendar?day=${today}&add=1#day`} className="small">+ Add</Link>
            </div>
            {(todayItems?.length || todayEvents?.length) ? (
              <div className="card" style={{ padding: "6px 16px" }}>
                <ul className="cal-items">
                  {[
                    ...((todayEvents || []) as ProgramEvent[]).map((e) => ({ start_time: e.start_time, node: <EventRow key={"e" + e.id} event={e} /> })),
                    ...((todayItems || []) as CalendarItem[]).map((i) => ({ start_time: i.start_time, node: <ItemRow key={i.id} item={i} returnTo="/" /> })),
                  ].sort(byTime).map((x) => x.node)}
                </ul>
              </div>
            ) : (
              <p className="small muted" style={{ margin: 0 }}>
                Nothing planned today. <Link href={`/calendar?day=${today}&add=1#day`}>Add a case or to-do</Link>.
              </p>
            )}
          </section>
        </div>

        <div className="home-main">
          <section className="home-block review" aria-label="This week in review">
            <div className="between" style={{ alignItems: "baseline" }}>
              <h2 className="review-title">This week in review <span className="muted review-dates">{weekLabel}</span></h2>
              <Link href="/this-week" className="small">All posts ›</Link>
            </div>

            <div className="review-stats" aria-label="Your week">
              <Link href={`/calendar?view=week`} className="review-stat">
                <span className="review-num">{cases}</span>
                <span className="review-lbl">{cases === 1 ? "case" : "cases"} this week</span>
              </Link>
              <Link href={`/calendar?view=week`} className="review-stat">
                <span className="review-num">{todos.length ? `${todosDone}/${todos.length}` : "0"}</span>
                <span className="review-lbl">to-dos done</span>
              </Link>
              <Link href={`/calendar?view=week`} className="review-stat">
                <span className="review-num">{weekEventCount ?? 0}</span>
                <span className="review-lbl">program {weekEventCount === 1 ? "event" : "events"}</span>
              </Link>
            </div>

            {feature ? (
              <Link href={`/this-week/${feature.slug}`} className="card review-feature">
                <div className="row">
                  <span className={"tag " + (CAT_CLASS[feature.category] || "")}>{feature.category}</span>
                  <span className="muted" style={{ fontSize: 12 }}>
                    {thisWeek.includes(feature) ? "This week" : "Latest"}{feature.publish_at ? ` · ${fmt(feature.publish_at.slice(0, 10), { month: "short", day: "numeric" })}` : ""}
                  </span>
                </div>
                <span className="serif review-feature-title">{feature.title}</span>
                <span className="review-feature-body">{excerpt(feature)}</span>
                <span className="muted" style={{ fontSize: 13 }}>{[feature.author_name, `${readMins(feature.body)} min read`].filter(Boolean).join(" · ")}</span>
              </Link>
            ) : (
              <p className="small muted" style={{ margin: 0 }}>Nothing posted in {NAME} yet.</p>
            )}

            {others.length > 0 && (
              <ul className="list-rows">
                {others.map((p) => (
                  <li key={p.slug}>
                    <Link href={`/this-week/${p.slug}`} className="list-row">
                      <span className="list-row-title">{p.title}</span>
                      <span className="list-row-meta">
                        <span className="hide-sm">{p.category}</span>
                        <span aria-hidden="true" className="chev-right">›</span>
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
            )}

            {(didactics?.takeaways?.length || quote) && (
              <div className="review-extras">
                {didactics?.takeaways?.length > 0 && (
                  <section className="card" style={{ flex: "2 1 300px" }}>
                    <h3 style={{ fontSize: 15, fontWeight: 600 }}>Didactics takeaways</h3>
                    <Link href={`/this-week/${didactics.slug}`} style={{ fontWeight: 500, fontSize: 14 }}>{didactics.title}</Link>
                    <ul style={{ margin: 0, paddingLeft: 18, fontSize: 14 }}>
                      {(didactics.takeaways as string[]).slice(0, 4).map((t, i) => <li key={i}>{t}</li>)}
                    </ul>
                  </section>
                )}
                {quote && (
                  <figure className="private" style={{ margin: 0, padding: 18, flex: "1 1 220px" }}>
                    <span style={{ fontSize: 11, fontWeight: 600, letterSpacing: ".06em", textTransform: "uppercase" }}>Quote of the week</span>
                    <blockquote className="serif" style={{ margin: 0, fontSize: 17, lineHeight: 1.45, color: "var(--ink)" }}>“{quote.takeaways[0]}”</blockquote>
                    {quote.source && <figcaption>— {quote.source}</figcaption>}
                  </figure>
                )}
              </div>
            )}
          </section>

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
        </div>
      </div>
    </div>
  );
}
