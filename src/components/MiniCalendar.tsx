"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";

export type MiniChip = { key: string; title: string; cls: string };

const WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

// Home's small month calendar. The expand button opens the same month
// full screen with each day's entries; the full calendar is one link away.
export default function MiniCalendar({
  title, month, today, weeks, chips, prevHref, nextHref, todayHref, startExpanded,
}: {
  title: string;
  month: string; // YYYY-MM shown
  today: string;
  weeks: string[][];
  chips: Record<string, MiniChip[]>;
  prevHref: string;
  nextHref: string;
  todayHref: string;
  startExpanded?: boolean;
}) {
  const [big, setBig] = useState(!!startExpanded);
  const closeRef = useRef<HTMLButtonElement>(null);
  const openRef = useRef<HTMLButtonElement>(null);

  useEffect(() => setBig(!!startExpanded), [startExpanded]);

  useEffect(() => {
    if (!big) return;
    closeRef.current?.focus();
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") setBig(false); };
    window.addEventListener("keydown", onKey);
    return () => {
      document.body.style.overflow = prev;
      window.removeEventListener("keydown", onKey);
    };
  }, [big]);

  const close = () => {
    setBig(false);
    requestAnimationFrame(() => openRef.current?.focus());
  };
  // Keep the expanded view open while paging months.
  const keep = (href: string) => (big ? href + (href.includes("?") ? "&" : "?") + "big=1" : href);
  const dayHref = (d: string) => `/calendar?date=${d}&day=${d}#day`;
  const label = (d: string, n: number) =>
    `${new Date(d + "T00:00:00Z").toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric", timeZone: "UTC" })}, ${n} ${n === 1 ? "entry" : "entries"}`;

  const nav = (
    <div className="row" style={{ gap: 4 }}>
      <Link className="btn btn-sm" href={keep(prevHref)} scroll={false} aria-label="Previous month">‹</Link>
      <Link className="btn btn-sm" href={keep(todayHref)} scroll={false}>Today</Link>
      <Link className="btn btn-sm" href={keep(nextHref)} scroll={false} aria-label="Next month">›</Link>
    </div>
  );

  const grid = (
    <div className={big ? "cal-month mini-big-grid" : "mini-grid"}>
      <div className="cal-head">{WEEKDAYS.map((w) => <span key={w}>{big ? w : w[0]}</span>)}</div>
      {weeks.map((wk) => (
        <div key={wk[0]} className="cal-week">
          {wk.map((d) => {
            const list = chips[d] || [];
            const cls = ["cal-cell", d.slice(0, 7) !== month && "out", d === today && "today"].filter(Boolean).join(" ");
            return (
              <Link key={d} href={dayHref(d)} className={cls} aria-label={label(d, list.length)}>
                <span className="cal-num">{Number(d.slice(8))}</span>
                {big && (
                  <span className="cal-chips">
                    {list.slice(0, 4).map((c) => <span key={c.key} className={"cal-chip " + c.cls}>{c.title}</span>)}
                    {list.length > 4 && <span className="cal-more">+{list.length - 4} more</span>}
                  </span>
                )}
                <span className="cal-dots mini-dots" aria-hidden="true">
                  {list.slice(0, 3).map((c) => <span key={c.key} className={"cal-dot " + c.cls} />)}
                </span>
              </Link>
            );
          })}
        </div>
      ))}
    </div>
  );

  return (
    <>
      <section className="card mini-cal" aria-label={`Calendar, ${title}`}>
        <div className="between" style={{ alignItems: "center", gap: 8 }}>
          <h2 className="mini-cal-title"><Link href="/calendar">{title}</Link></h2>
          <div className="row" style={{ gap: 4 }}>
            {nav}
            <button ref={openRef} type="button" className="btn btn-sm mini-expand" onClick={() => setBig(true)} aria-label="Expand calendar" title="Expand calendar">
              <svg width="15" height="15" viewBox="0 0 16 16" aria-hidden="true"><path d="M9.5 2.5h4v4M6.5 13.5h-4v-4M13.5 2.5 9 7M2.5 13.5 7 9" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" /></svg>
            </button>
          </div>
        </div>
        {!big && grid}
        <div className="cal-legend mini-legend" aria-hidden="true">
          <span><i className="cal-dot cal-kind-program" /> Program</span>
          <span><i className="cal-dot cal-kind-case" /> Case</span>
          <span><i className="cal-dot cal-kind-todo" /> To-do</span>
          <span><i className="cal-dot cal-kind-date" /> Date</span>
        </div>
      </section>

      {big && (
        <div className="mini-overlay" role="dialog" aria-modal="true" aria-label={`Calendar, ${title}`} onClick={(e) => { if (e.target === e.currentTarget) close(); }}>
          <div className="mini-panel">
            <div className="between" style={{ alignItems: "center", gap: 10 }}>
              <div className="row" style={{ gap: 10 }}>
                <h2 style={{ fontSize: 20, fontWeight: 600 }}>{title}</h2>
                {nav}
              </div>
              <div className="row" style={{ gap: 8 }}>
                <Link className="btn btn-sm" href="/calendar">Open full calendar</Link>
                <Link className="btn btn-sm btn-primary" href={`/calendar?day=${today}&add=1#day`}>+ Add</Link>
                <button ref={closeRef} type="button" className="btn btn-sm" onClick={close} aria-label="Close expanded calendar">
                  <svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5l9 9M12.5 3.5l-9 9" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" /></svg>
                </button>
              </div>
            </div>
            {grid}
          </div>
        </div>
      )}
    </>
  );
}
