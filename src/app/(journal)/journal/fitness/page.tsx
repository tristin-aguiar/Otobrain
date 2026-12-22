import Link from "next/link";
import { DeleteForm, Meter } from "@/components/journal";
import { TARGETS, TEST_WEEKS } from "@/lib/bootcamp";
import { fmt, startOfWeek, todayISO } from "@/lib/dates";
import { clock, requireJournal, rows, WORKOUT_KIND, type FitnessTest, type Workout } from "@/lib/journal";
import { addWorkout, deleteWorkout, saveFitnessTest } from "@/lib/journal-actions";

export const metadata = { title: "Fitness log" };

export default async function FitnessPage() {
  const { supabase, userId } = await requireJournal();
  const today = todayISO();
  const week = startOfWeek(today);
  const [wRes, tRes] = await Promise.all([
    supabase.from("journal_workouts").select("*").eq("user_id", userId).order("day", { ascending: false }).order("id", { ascending: false }).limit(60),
    supabase.from("journal_fitness_tests").select("*").eq("user_id", userId),
  ]);
  const workouts = rows<Workout>(wRes);
  const tests = new Map(rows<FitnessTest>(tRes).map((t) => [t.week, t]));
  const mine = workouts.filter((w) => w.day >= week);
  const cell = (w: string, f: (t: FitnessTest) => string | number | null) => { const t = tests.get(w); return (t && f(t)) || "–"; };
  // The test to fill in now: the latest one that has come round, or the first.
  const current = [...TEST_WEEKS].reverse().find((w) => w <= today) || TEST_WEEKS[0];
  const cur = tests.get(current);

  return (
    <>
      <div className="stat-grid">
        <Meter label="Workouts this week" value={mine.length} target={TARGETS.workouts} />
        <Meter label="Strength this week" value={mine.filter((w) => w.kind === "strength").length} target={2} />
        <Meter label="Cardio this week" value={mine.filter((w) => w.kind === "cardio").reduce((a, w) => a + w.minutes, 0)} target={TARGETS.cardio} unit="min" />
      </div>

      <section className="card">
        <h2>Log a workout</h2>
        <form action={addWorkout} className="stack">
          <div className="cal-form-row">
            <label className="field" style={{ flex: "1 1 130px" }}>Type<select name="kind" defaultValue="strength">{Object.entries(WORKOUT_KIND).map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select></label>
            <label className="field" style={{ flex: "2 1 200px" }}>What I did<input name="title" maxLength={120} placeholder="e.g. Strength A, or an easy run" /></label>
            <label className="field" style={{ flex: "1 1 130px" }}>Day<input name="day" type="date" defaultValue={today} max={today} required /></label>
          </div>
          <div className="cal-form-row">
            <label className="field" style={{ flex: "1 1 100px" }}>Minutes<input name="minutes" type="number" min={1} max={1440} inputMode="numeric" required /></label>
            <label className="field" style={{ flex: "1 1 100px" }}>Miles (optional)<input name="miles" type="number" min={0} max={500} step={0.01} inputMode="decimal" /></label>
            <label className="field" style={{ flex: "1 1 130px" }}>Effort<select name="effort" defaultValue=""><option value="">Not set</option><option value={1}>1, easy</option><option value={2}>2</option><option value={3}>3, moderate</option><option value={4}>4</option><option value={5}>5, all out</option></select></label>
          </div>
          <label className="field">Sets, weights or how it felt<textarea name="notes" rows={3} maxLength={5000} placeholder={"Squat 3 x 8 at 135\nRow 3 x 10 at 95"} /></label>
          <div><button className="btn btn-primary" type="submit">Save workout</button></div>
        </form>
      </section>

      <section className="stack">
        <h2 className="group-title" style={{ margin: 0 }}>Workouts</h2>
        {workouts.length === 0 && <div className="empty">No workouts logged yet.</div>}
        {workouts.length > 0 && (
          <div className="list-box" style={{ padding: "4px 16px" }}>
            {workouts.map((w) => (
              <details key={w.id} className="log-row">
                <summary>
                  <span className="log-day">{fmt(w.day, { month: "short", day: "numeric" })}</span>
                  <span className="log-title">{w.title}</span>
                  <span className="small muted">{[WORKOUT_KIND[w.kind] !== w.title && WORKOUT_KIND[w.kind], `${w.minutes} min`, w.miles && `${w.miles} mi`].filter(Boolean).join(" · ")}</span>
                </summary>
                {w.effort && <p className="small muted" style={{ margin: "0 0 6px" }}>Effort {w.effort} of 5</p>}
                {w.notes && <p style={{ margin: "0 0 10px", whiteSpace: "pre-line", fontSize: 14 }}>{w.notes}</p>}
                <p style={{ margin: "0 0 10px" }}><Link className="btn btn-sm" href={`/journal/post?workout=${w.id}`}>{w.post ? "Open my post draft" : "Turn into a post"}</Link></p>
                <DeleteForm action={deleteWorkout.bind(null, w.id)} what="workout" />
              </details>
            ))}
          </div>
        )}
      </section>

      <section className="card" id="test" style={{ scrollMarginTop: 80 }}>
        <h2>Fitness test</h2>
        <p className="small muted" style={{ margin: 0 }}>Three times on the road. Goal: beat January.</p>
        <div className="table-box">
          <table className="data" style={{ minWidth: 0 }}>
            <thead><tr><th scope="col">Test</th>{TEST_WEEKS.map((w) => <th scope="col" key={w}>{fmt(w, { month: "short", day: "numeric" })}</th>)}</tr></thead>
            <tbody>
              <tr><td>Mile</td>{TEST_WEEKS.map((w) => <td key={w}>{cell(w, (t) => clock(t.mile_seconds))}</td>)}</tr>
              <tr><td>Push-ups</td>{TEST_WEEKS.map((w) => <td key={w}>{cell(w, (t) => t.pushups == null ? null : String(t.pushups))}</td>)}</tr>
              <tr><td>Plank</td>{TEST_WEEKS.map((w) => <td key={w}>{cell(w, (t) => clock(t.plank_seconds))}</td>)}</tr>
              <tr><td>Dead hang</td>{TEST_WEEKS.map((w) => <td key={w}>{cell(w, (t) => clock(t.hang_seconds))}</td>)}</tr>
            </tbody>
          </table>
        </div>
        <form key={JSON.stringify(cur ?? null)} action={saveFitnessTest.bind(null, current)} className="stack">
          <strong className="small">Results for the week of {fmt(current, { month: "long", day: "numeric" })}</strong>
          <div className="cal-form-row">
            {([["mile", "Mile (min:sec)", clock(cur?.mile_seconds)], ["plank", "Plank (min:sec)", clock(cur?.plank_seconds)], ["hang", "Dead hang (min:sec)", clock(cur?.hang_seconds)]] as const).map(([n, l, v]) => (
              <label key={n} className="field" style={{ flex: "1 1 130px" }}>{l}<input name={n} defaultValue={v} pattern="\d{1,3}:[0-5]\d" title="Minutes and seconds, like 8:30" placeholder="0:00" /></label>
            ))}
            <label className="field" style={{ flex: "1 1 130px" }}>Push-ups in a row<input name="pushups" type="number" min={0} max={1000} inputMode="numeric" defaultValue={cur?.pushups ?? ""} /></label>
          </div>
          <div><button className="btn" type="submit">Save results</button></div>
        </form>
      </section>
    </>
  );
}
