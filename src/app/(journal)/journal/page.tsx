import Link from "next/link";
import ReflectionComposer from "@/components/ReflectionComposer";
import { audioLinks, EntryCard, Meter, Tick } from "@/components/journal";
import { ALL_WEEKS, DAY_ONE, PLAN_START, TARGETS, WEEK_STEPS, weekKey } from "@/lib/bootcamp";
import { addDays, fmt, isISODate, startOfWeek, todayISO } from "@/lib/dates";
import { requireJournal, rows, type Entry, type Reading, type WeekLog, type Workout } from "@/lib/journal";
import { saveWeek } from "@/lib/journal-actions";

export const metadata = { title: "My Journal" };

export default async function JournalPage({ searchParams }: { searchParams: Promise<{ week?: string; saved?: string }> }) {
  const [sp, { supabase, userId }] = await Promise.all([searchParams, requireJournal()]);
  const today = todayISO();
  const thisWeek = startOfWeek(today);
  const week = isISODate(sp.week) && startOfWeek(sp.week) <= thisWeek ? startOfWeek(sp.week) : thisWeek;
  const end = addDays(week, 6);
  const topic = ALL_WEEKS.find((w) => w.start === week);

  const [checkRes, weekRes, workoutRes, readingRes, entryRes] = await Promise.all([
    supabase.from("journal_checks").select("key").eq("user_id", userId),
    supabase.from("journal_weeks").select("*").eq("user_id", userId).eq("week", week),
    supabase.from("journal_workouts").select("*").eq("user_id", userId).gte("day", week).lte("day", end),
    supabase.from("journal_reading").select("*").eq("user_id", userId).gte("day", week).lte("day", end),
    supabase.from("journal_entries").select("*").eq("user_id", userId).order("day", { ascending: false }).order("id", { ascending: false }).limit(3),
  ]);
  const done = new Set(rows<{ key: string }>(checkRes).map((c) => c.key));
  const log = rows<WeekLog>(weekRes)[0];
  const workouts = rows<Workout>(workoutRes);
  const reading = rows<Reading>(readingRes);
  const entries = rows<Entry>(entryRes);
  const audio = await audioLinks(supabase, entries);
  const sum = (xs: { minutes: number }[]) => xs.reduce((a, x) => a + x.minutes, 0);
  const daysTo = Math.round((Date.parse(DAY_ONE) - Date.parse(today)) / 864e5);
  const isSunday = today === addDays(thisWeek, 6);
  const range = `${fmt(week, { month: "short", day: "numeric" })} to ${fmt(end, { month: "short", day: "numeric" })}`;

  return (
    <>
      {week === thisWeek && <ReflectionComposer userId={userId} today={today} />}

      <section className="card" aria-label="Bootcamp this week">
        <span className="small muted">
          Road to ENT Intern Year Bootcamp{daysTo > 0 ? ` · ${daysTo} days to day one` : ""}
        </span>
        {topic ? (
          <>
            <h2 className="serif" style={{ fontSize: 20 }}>Week {topic.n}. {topic.title}</h2>
            <div className="row" style={{ gap: 18 }}>
              {WEEK_STEPS.map((s) => <Tick key={s.key} k={weekKey(topic.n, s.key)} on={done.has(weekKey(topic.n, s.key))} label={s.label} />)}
            </div>
            {topic.phase.hands && <p className="small" style={{ margin: 0 }}><strong>Practice:</strong> {topic.phase.hands}</p>}
          </>
        ) : (
          <h2 className="serif" style={{ fontSize: 20 }}>
            {week < PLAN_START ? `Week 1 starts ${fmt(PLAN_START, { weekday: "long", month: "long", day: "numeric" })}` : "The study weeks are done. Rest and get ready."}
          </h2>
        )}
        <Link href="/journal/plan" className="small">{week < PLAN_START ? "Open the setup list and plan" : "Open the full plan"} ›</Link>
      </section>

      <section className="stack" aria-label="Weekly totals">
        <div className="between" style={{ alignItems: "center" }}>
          <h2 className="group-title" style={{ margin: 0 }}>{week === thisWeek ? "This week" : "Week of"} · {range}</h2>
          <div className="row">
            <Link className="btn btn-sm" href={`/journal?week=${addDays(week, -7)}`}>‹ Earlier</Link>
            {week < thisWeek && <Link className="btn btn-sm" href={addDays(week, 7) === thisWeek ? "/journal" : `/journal?week=${addDays(week, 7)}`}>Later ›</Link>}
          </div>
        </div>
        <div className="stat-grid">
          <Meter label="Workouts" value={workouts.length} target={TARGETS.workouts} />
          <Meter label="Cardio" value={sum(workouts.filter((w) => w.kind === "cardio"))} target={TARGETS.cardio} unit="min" />
          <Meter label="Reading" value={sum(reading)} target={TARGETS.reading} unit="min" />
          <Meter label="Study" value={log?.study_hours ?? null} target={TARGETS.study} unit="hours" />
        </div>
        <div className="row">
          <Link className="btn btn-sm" href="/journal/fitness">Log a workout</Link>
          <Link className="btn btn-sm" href="/journal/books">Log reading</Link>
        </div>
      </section>

      <details className="card entry-drop" id="check-in" open={isSunday || week !== thisWeek || !!log || sp.saved === "1"} style={{ scrollMarginTop: 80 }}>
        <summary className="entry-drop-summary"><span><span className="chev" aria-hidden="true">›</span>Sunday check-in</span></summary>
        <form key={week} action={saveWeek.bind(null, week)} className="stack" style={{ marginTop: 10 }}>
          <div className="cal-form-row">
            <label className="field" style={{ flex: "1 1 140px" }}>Study hours<input name="study_hours" type="number" min={0} max={168} step={0.5} inputMode="decimal" defaultValue={log?.study_hours ?? ""} /></label>
            <label className="field" style={{ flex: "1 1 140px" }}>
              Energy
              <select name="energy" defaultValue={log?.energy ?? ""}>
                <option value="">Not set</option>
                <option value={1}>1, running on empty</option><option value={2}>2</option><option value={3}>3, steady</option><option value={4}>4</option><option value={5}>5, full of energy</option>
              </select>
            </label>
          </div>
          <label className="field">What gave me energy?<textarea name="gave" rows={2} defaultValue={log?.gave} maxLength={5000} /></label>
          <label className="field">What drained me?<textarea name="drained" rows={2} defaultValue={log?.drained} maxLength={5000} /></label>
          <label className="field">One thing to change next week<textarea name="change_next" rows={2} defaultValue={log?.change_next} maxLength={5000} /></label>
          <div className="row">
            <button className="btn btn-primary" type="submit">Save check-in</button>
            {sp.saved === "1" && <span className="small" role="status" style={{ color: "var(--ok)", fontWeight: 600 }}>Saved</span>}
          </div>
        </form>
      </details>

      {entries.length > 0 && (
        <section className="stack" aria-label="Recent reflections">
          <div className="between" style={{ alignItems: "baseline" }}>
            <h2 className="group-title">Recent reflections</h2>
            <Link href="/journal/reflections" className="small">All reflections ›</Link>
          </div>
          {entries.map((e) => <EntryCard key={e.id} entry={e} audio={e.audio_path ? audio[e.audio_path] : undefined} />)}
        </section>
      )}
    </>
  );
}
