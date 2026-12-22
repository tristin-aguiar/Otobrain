import Link from "next/link";
import { Meter } from "@/components/journal";
import { ALL_WEEKS, GOALS, PLAN_END, PLAN_START, TARGETS, weekKey } from "@/lib/bootcamp";
import { fmt, startOfWeek, todayISO } from "@/lib/dates";
import { requireJournal, rows, type Reading, type WeekLog, type Workout } from "@/lib/journal";

export const metadata = { title: "Journal progress" };

export default async function ProgressPage() {
  const { supabase, userId } = await requireJournal();
  const inPlan = (t: string, cols: string) => supabase.from(t).select(cols).eq("user_id", userId).gte("day", PLAN_START).lte("day", PLAN_END).limit(1000);
  const [cRes, wRes, woRes, rRes, bRes] = await Promise.all([
    supabase.from("journal_checks").select("key").eq("user_id", userId),
    supabase.from("journal_weeks").select("*").eq("user_id", userId),
    inPlan("journal_workouts", "day, kind, minutes"),
    inPlan("journal_reading", "day, minutes"),
    supabase.from("journal_books").select("id").eq("user_id", userId).eq("status", "finished"),
  ]);
  const done = new Set(rows<{ key: string }>(cRes).map((c) => c.key));
  const logs = new Map(rows<WeekLog>(wRes).map((w) => [w.week, w]));
  const sums = new Map<string, { workouts: number; cardio: number; reading: number }>();
  const at = (day: string) => {
    const k = startOfWeek(day);
    if (!sums.has(k)) sums.set(k, { workouts: 0, cardio: 0, reading: 0 });
    return sums.get(k)!;
  };
  for (const w of rows<Workout>(woRes)) { const s = at(w.day); s.workouts++; if (w.kind === "cardio") s.cardio += w.minutes; }
  for (const r of rows<Reading>(rRes)) at(r.day).reading += r.minutes;
  const thisWeek = startOfWeek(todayISO());
  const good = Array.from(sums.values()).filter((s) => s.workouts >= TARGETS.workouts).length;
  const met = (v: number | null | undefined, t: number) => (v != null && v >= t ? { color: "var(--ok)", fontWeight: 600 } : undefined);

  return (
    <>
      <div className="stat-grid">
        <Meter label="Topics studied" value={ALL_WEEKS.filter((w) => done.has(weekKey(w.n, "study"))).length} target={ALL_WEEKS.length} />
        <Meter label="Episodes filmed" value={ALL_WEEKS.filter((w) => done.has(weekKey(w.n, "video"))).length} target={ALL_WEEKS.length} />
        <Meter label="Weeks with 4 workouts" value={good} target={GOALS.goodWeeks} />
        <Meter label="Books finished" value={rows(bRes).length} target={GOALS.books} />
      </div>
      <p className="small muted" style={{ margin: 0 }}>Green means the weekly target was met: {TARGETS.study} study hours, {TARGETS.workouts} workouts, {TARGETS.cardio} cardio minutes, {TARGETS.reading} reading minutes.</p>
      <div className="table-box">
        <table className="data">
          <thead><tr><th scope="col">Week of</th><th scope="col">Study</th><th scope="col">Workouts</th><th scope="col">Cardio</th><th scope="col">Reading</th><th scope="col">Energy</th><th scope="col">One thing to change</th></tr></thead>
          <tbody>
            {ALL_WEEKS.map((w) => {
              const s = sums.get(w.start);
              const l = logs.get(w.start);
              const label = fmt(w.start, { month: "short", day: "numeric" });
              return (
                <tr key={w.start} style={w.start === thisWeek ? { background: "var(--selected)" } : undefined}>
                  <td style={{ whiteSpace: "nowrap" }}>{w.start <= thisWeek ? <Link className="row-link" href={`/journal?week=${w.start}`}>{label}</Link> : <span className="muted">{label}</span>}</td>
                  <td style={met(l?.study_hours, TARGETS.study)}>{l?.study_hours ?? ""}</td>
                  <td style={met(s?.workouts, TARGETS.workouts)}>{s?.workouts || ""}</td>
                  <td style={met(s?.cardio, TARGETS.cardio)}>{s?.cardio || ""}</td>
                  <td style={met(s?.reading, TARGETS.reading)}>{s?.reading || ""}</td>
                  <td>{l?.energy ?? ""}</td>
                  <td>{l?.change_next}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </>
  );
}
