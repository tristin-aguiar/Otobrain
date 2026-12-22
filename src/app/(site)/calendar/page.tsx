import Link from "next/link";
import { cookies } from "next/headers";
import { getSessionProfile } from "@/lib/supabase/server";
import { ItemForm, ItemRow, QuickAdd } from "@/components/calendar";
import CalendarViewPrefs from "@/components/CalendarViewPrefs";
import { WEEKDAYS, addDays, addMonths, fmt, isISODate, monthGrid, startOfWeek, todayISO } from "@/lib/dates";
import { byTime, shortTime, type CalendarItem } from "@/lib/calendar";
import { EventForm, EventRow } from "@/components/program-events";
import type { ProgramEvent } from "@/lib/program-events";

export const metadata = { title: "My calendar" };

type SP = { view?: string; date?: string; day?: string; add?: string };

export default async function CalendarPage({ searchParams }: { searchParams: Promise<SP> }) {
  const sp = await searchParams;
  const today = todayISO();
  // The view comes from the link, else the last one this device used
  // (phones start on the agenda; see CalendarViewPrefs).
  const saved = (await cookies()).get("cal_view")?.value;
  const pick = (v?: string) => (v === "week" || v === "agenda" || v === "month" ? v : null);
  const view = pick(sp.view) ?? pick(saved) ?? "month";
  const date = isISODate(sp.date) ? sp.date : isISODate(sp.day) ? sp.day : today;
  const day = isISODate(sp.day) ? sp.day : null;

  const AGENDA_DAYS = 14;
  const weeks =
    view === "month" ? monthGrid(date)
    : view === "week" ? [Array.from({ length: 7 }, (_, i) => addDays(startOfWeek(date), i))]
    : [Array.from({ length: AGENDA_DAYS }, (_, i) => addDays(date, i))];
  const from = weeks[0][0];
  const lastWeek = weeks[weeks.length - 1];
  const to = lastWeek[lastWeek.length - 1];

  const { supabase, user, isAdmin, profile } = await getSessionProfile();
  const [{ data }, { data: evData }] = await Promise.all([
    supabase.from("calendar_items").select("*").eq("user_id", user!.id).gte("day", from).lte("day", to).order("day").order("kind").order("id"),
    // Shared program events: the database returns only those meant for this user's program.
    supabase.from("program_events").select("*").gte("day", from).lte("day", to).order("day").order("start_time", { nullsFirst: true }),
  ]);
  const items = (data || []) as CalendarItem[];
  const events = (evData || []) as ProgramEvent[];
  const on = (d: string) => items.filter((i) => i.day === d).sort(byTime);
  const evOn = (d: string) => events.filter((e) => e.day === d).sort(byTime);
  type Chip = { key: string; title: string; cls: string; start_time: string | null };
  const chipsOn = (d: string): Chip[] => [
    ...evOn(d).map((e) => ({ key: "e" + e.id, title: e.title, cls: "cal-kind-program", start_time: e.start_time })),
    ...on(d).map((i) => ({ key: "i" + i.id, title: i.title, cls: "cal-kind-" + i.kind + (i.done ? " done-text" : ""), start_time: i.start_time })),
  ].sort(byTime);

  const q = (o: Partial<SP>) => {
    const p = new URLSearchParams();
    const m: SP = { view, date, ...o };
    if (m.view) p.set("view", m.view);
    if (m.date && m.date !== today) p.set("date", m.date);
    if (m.day) p.set("day", m.day);
    if (m.add) p.set("add", m.add);
    const s = p.toString();
    return "/calendar" + (s ? "?" + s : "");
  };
  const step = view === "week" ? 7 : AGENDA_DAYS;
  const prev = view === "month" ? addMonths(date, -1) : addDays(date, -step);
  const next = view === "month" ? addMonths(date, 1) : addDays(date, step);
  const title = view === "month" ? fmt(date, { month: "long", year: "numeric" }) : `${fmt(from, { month: "short", day: "numeric" })} – ${fmt(to, { month: "short", day: "numeric", year: "numeric" })}`;
  const unit = view === "month" ? "month" : view === "week" ? "week" : "two weeks";
  const VIEWS = [["agenda", "Agenda"], ["week", "Week"], ["month", "Month"]] as const;
  const here = q({ day: day ?? undefined });

  return (
    <>
      <CalendarViewPrefs view={view} explicit={!!pick(sp.view)} hasSaved={!!pick(saved)} />
      <header className="between">
        <div className="stack" style={{ gap: 6 }}>
          <span className="tag tag-private" style={{ alignSelf: "flex-start" }}>Private · only you can see this</span>
          <h1 className="page-title">My calendar</h1>
        </div>
        <div className="row" style={{ gap: 8 }}>
          <Link className="btn btn-sm" href="/calendar/settings" aria-label="Reminders and calendar link settings">Settings</Link>
          {isAdmin && <Link className="btn" href={q({ day: day ?? today, add: "event" }) + "#day"}>+ Program event</Link>}
          <Link className="btn btn-primary" href={q({ day: day ?? today, add: "1" }) + "#day"}>+ Add</Link>
        </div>
      </header>

      <div className="between" style={{ alignItems: "center" }}>
        <div className="row" style={{ gap: 6 }}>
          <Link className="btn btn-sm" href={q({ date: prev, day: undefined })} aria-label={`Previous ${unit}`}>‹</Link>
          <Link className="btn btn-sm" href={q({ date: today, day: undefined })}>Today</Link>
          <Link className="btn btn-sm" href={q({ date: next, day: undefined })} aria-label={`Next ${unit}`}>›</Link>
          <h2 style={{ fontSize: 18, fontWeight: 600, marginLeft: 6 }}>{title}</h2>
        </div>
        <div className="row" role="tablist" aria-label="View" style={{ gap: 4, padding: 4, background: "var(--tabs)", borderRadius: 10 }}>
          {VIEWS.map(([v, label]) => (
            <Link key={v} role="tab" aria-selected={view === v} href={q({ view: v, day: day ?? undefined })} className="btn btn-sm" style={view === v ? {} : { background: "transparent", border: 0, color: "var(--muted2)" }}>{label}</Link>
          ))}
        </div>
      </div>

      <div className="cal-layout">
        {view === "month" ? (
          <section className="cal-month" aria-label={title}>
            <div className="cal-head">{WEEKDAYS.map((w) => <span key={w}>{w}</span>)}</div>
            {weeks.map((wk) => (
              <div key={wk[0]} className="cal-week">
                {wk.map((d) => {
                  const list = chipsOn(d);
                  const cls = ["cal-cell", d.slice(0, 7) !== date.slice(0, 7) && "out", d === today && "today", d === day && "sel"].filter(Boolean).join(" ");
                  return (
                    <Link key={d} href={q({ day: d }) + "#day"} className={cls} aria-label={`${fmt(d, { weekday: "long", month: "long", day: "numeric" })}, ${list.length} ${list.length === 1 ? "entry" : "entries"}`}>
                      <span className="cal-num">{Number(d.slice(8))}</span>
                      <span className="cal-chips">
                        {list.slice(0, 3).map((c) => (
                          <span key={c.key} className={"cal-chip " + c.cls}>{c.start_time && <b className="cal-chip-time">{shortTime(c.start_time)}</b>}{c.title}</span>
                        ))}
                        {list.length > 3 && <span className="cal-more">+{list.length - 3} more</span>}
                      </span>
                      <span className="cal-dots" aria-hidden="true">
                        {list.slice(0, 4).map((c) => <span key={c.key} className={"cal-dot " + c.cls} />)}
                      </span>
                    </Link>
                  );
                })}
              </div>
            ))}
            <div className="cal-legend" aria-hidden="true">
              <span><i className="cal-dot cal-kind-program" /> Program</span>
              <span><i className="cal-dot cal-kind-case" /> Case</span>
              <span><i className="cal-dot cal-kind-todo" /> To-do</span>
              <span><i className="cal-dot cal-kind-note" /> Note</span>
              <span><i className="cal-dot cal-kind-date" /> Date</span>
            </div>
          </section>
        ) : (
          <section className="cal-weeklist" aria-label={title}>
            {view === "agenda" && !items.length && !events.length && (
              <div className="empty">Nothing in the next two weeks. Tap a day&apos;s <b>+ Add</b>, or use <b>+ Add</b> at the top.</div>
            )}
            {weeks[0].map((d) => {
              const list = on(d);
              const evs = evOn(d);
              // The agenda skips empty days, except today.
              if (view === "agenda" && !list.length && !evs.length && d !== today) return null;
              return (
                <div key={d} className={"cal-weekday" + (d === today ? " today" : "") + (d === day ? " sel" : "")}>
                  <div className="between" style={{ alignItems: "baseline" }}>
                    <Link href={q({ day: d }) + "#day"} className="cal-weekday-name">{fmt(d, { weekday: "long", month: "short", day: "numeric" })}{d === today && <span className="tag tag-shared" style={{ marginLeft: 8 }}>Today</span>}</Link>
                    <Link href={q({ day: d }) + "#day"} className="small">+ Add</Link>
                  </div>
                  {list.length || evs.length ? (
                    <ul className="cal-items">
                      {[
                        ...evs.map((e) => ({ start_time: e.start_time, node: <EventRow key={"e" + e.id} event={e} /> })),
                        ...list.map((i) => ({ start_time: i.start_time, node: <ItemRow key={i.id} item={i} returnTo={q({ day: day ?? undefined })} /> })),
                      ].sort(byTime).map((x) => x.node)}
                    </ul>
                  ) : (
                    <span className="small muted">Nothing planned</span>
                  )}
                </div>
              );
            })}
          </section>
        )}

        {day && (
          <aside id="day" className="card cal-day" aria-label={fmt(day, { weekday: "long", month: "long", day: "numeric" })}>
            <div className="between" style={{ alignItems: "center" }}>
              <h2 style={{ fontSize: 17 }}>{fmt(day, { weekday: "long", month: "long", day: "numeric" })}</h2>
              <Link href={q({ day: undefined })} className="small" aria-label="Close day">Close</Link>
            </div>
            {evOn(day).length > 0 && (
              <div className="stack" style={{ gap: 4 }}>
                <span className="small muted">From your program</span>
                <ul className="cal-items">{evOn(day).map((e) => <EventRow key={e.id} event={e} />)}</ul>
              </div>
            )}
            {on(day).length > 0 ? (
              <div className="stack" style={{ gap: 4 }}>
                {evOn(day).length > 0 && <span className="small muted">Yours (private)</span>}
                <ul className="cal-items">{on(day).map((i) => <ItemRow key={i.id} item={i} returnTo={here} />)}</ul>
              </div>
            ) : (
              null
            )}
            {sp.add === "event" && isAdmin ? (
              <div className="stack" style={{ gap: 8 }}>
                <h3 style={{ fontSize: 15, fontWeight: 600 }}>New program event</h3>
                <p className="small muted" style={{ margin: 0 }}>Shared with residents. You can attach slides, handouts and articles next.</p>
                <EventForm day={day} program={profile?.program ?? null} />
              </div>
            ) : sp.add ? (
              <ItemForm day={day} returnTo={here} />
            ) : (
              <>
                <QuickAdd day={day} returnTo={here} moreHref={q({ day, add: "1" }) + "#day"} />
                {isAdmin && <Link className="small" href={q({ day, add: "event" }) + "#day"}>+ Program event for this day</Link>}
              </>
            )}
          </aside>
        )}
      </div>
    </>
  );
}
