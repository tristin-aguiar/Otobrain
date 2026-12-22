import Link from "next/link";
import { Tick } from "@/components/journal";
import { ALL_WEEKS, checkpointKey, PHASES, PLAN_START, SETUP, setupKey, WEEK_STEPS, weekKey } from "@/lib/bootcamp";
import { addDays, fmt, startOfWeek, todayISO } from "@/lib/dates";
import { requireJournal, rows } from "@/lib/journal";

export const metadata = { title: "Bootcamp plan" };

const GOALS = [
  "Recognize an airway, bleeding or infection emergency, and say the first three moves and who to call",
  "Do a complete head and neck exam the same way every time",
  "Present a consult in 60 seconds, with a clear question, a triage level and a plan",
  "Handle common floor calls, such as fever, low blood pressure, low urine output and pain",
  "Suture, tie and handle instruments without thinking about my hands",
];

export default async function PlanPage() {
  const { supabase, userId } = await requireJournal();
  const done = new Set(rows<{ key: string }>(await supabase.from("journal_checks").select("key").eq("user_id", userId)).map((c) => c.key));
  const today = todayISO();
  const week = startOfWeek(today);
  const day = (iso: string) => fmt(iso, { month: "short", day: "numeric" });
  const studied = ALL_WEEKS.filter((w) => done.has(weekKey(w.n, "study"))).length;
  const filmed = ALL_WEEKS.filter((w) => done.has(weekKey(w.n, "video"))).length;

  return (
    <>
      <header className="stack" style={{ gap: 6 }}>
        <h2 className="serif" style={{ fontSize: 24 }}>The Road to ENT Intern Year Bootcamp</h2>
        <p className="lead">One topic, one skill and one short video a week, January 4 to June 13. {studied} of {ALL_WEEKS.length} topics studied, {filmed} of {ALL_WEEKS.length} episodes filmed.</p>
      </header>

      <details className="card entry-drop">
        <summary className="entry-drop-summary"><span><span className="chev" aria-hidden="true">›</span>What day-one ready means</span></summary>
        <ol style={{ marginTop: 10 }}>{GOALS.map((x) => <li key={x}>{x}</li>)}</ol>
      </details>

      <details className="card entry-drop" open={today < PLAN_START}>
        <summary className="entry-drop-summary">
          <span><span className="chev" aria-hidden="true">›</span>Setup week</span>
          <span className="small muted">{SETUP.filter((_, i) => done.has(setupKey(i))).length}/{SETUP.length}</span>
        </summary>
        <div className="tick-list">{SETUP.map((s, i) => <Tick key={i} k={setupKey(i)} on={done.has(setupKey(i))} label={s} />)}</div>
      </details>

      {PHASES.map((p, pi) => {
        const from = p.weeks[0].start;
        const to = addDays(p.weeks[p.weeks.length - 1].start, 6);
        const total = p.weeks.length * WEEK_STEPS.length + p.checkpoints.length;
        const count = p.weeks.reduce((a, w) => a + WEEK_STEPS.filter((s) => done.has(weekKey(w.n, s.key))).length, 0) + p.checkpoints.filter((_, i) => done.has(checkpointKey(p.key, i))).length;
        return (
          <details key={p.key} className="card entry-drop" open={(week >= from && week <= to) || (pi === 0 && today < from)}>
            <summary className="entry-drop-summary">
              <span><span className="chev" aria-hidden="true">›</span>{pi + 1}. {p.name}</span>
              <span className="small muted">{day(from)} to {day(to)} · {count}/{total}</span>
            </summary>
            {p.hands && <p className="small" style={{ margin: "10px 0 0" }}><strong>Hands-on practice:</strong> {p.hands}</p>}
            <ul className="plan-weeks">
              {p.weeks.map((w) => (
                <li key={w.n} className={w.start === week ? "now" : undefined}>
                  <span className="small muted">Week of {day(w.start)}{w.start === week ? " · this week" : ""}</span>
                  <span className="plan-title">{w.n}. {w.title}</span>
                  <span className="small">
                    Start from:{" "}
                    {w.guides ? w.guides.map((x, i) => <span key={x.slug}>{i > 0 && ", "}<Link href={`/consult-guides/${x.slug}`}>{x.label}</Link></span>) : w.from}
                  </span>
                  <div className="row" style={{ gap: 18 }}>
                    {WEEK_STEPS.map((s) => <Tick key={s.key} k={weekKey(w.n, s.key)} on={done.has(weekKey(w.n, s.key))} label={s.label} />)}
                  </div>
                </li>
              ))}
            </ul>
            <div className="private" style={{ marginTop: 12 }}>
              <strong>Checkpoint</strong>
              {p.checkpoints.map((c, i) => <Tick key={i} k={checkpointKey(p.key, i)} on={done.has(checkpointKey(p.key, i))} label={c} />)}
            </div>
          </details>
        );
      })}
    </>
  );
}
