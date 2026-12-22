import Link from "next/link";
import PushSetup from "@/components/PushSetup";
import ReflectionComposer from "@/components/ReflectionComposer";
import { audioLinks, EntryCard, Meter, Tick } from "@/components/journal";
import { ALL_WEEKS, DAY_ONE, PLAN_START, TARGETS, WEEK_STEPS, weekKey } from "@/lib/bootcamp";
import { addDays, fmt, isISODate, startOfWeek, todayISO } from "@/lib/dates";
import { requireJournal, rows, type Book, type Entry, type JournalSettings, type Reading, type WeekLog, type Workout } from "@/lib/journal";
import { saveReminder, saveWeek } from "@/lib/journal-actions";
import { around, LOOK_BACK, monthsBack, nearest, opening, recap } from "@/lib/journal-text";

export const metadata = { title: "My Journal" };

export default async function JournalPage({ searchParams }: { searchParams: Promise<{ week?: string; saved?: string; reminder?: string }> }) {
  const [sp, { supabase, userId }] = await Promise.all([searchParams, requireJournal()]);
  const today = todayISO();
  const thisWeek = startOfWeek(today);
  const week = isISODate(sp.week) && startOfWeek(sp.week) <= thisWeek ? startOfWeek(sp.week) : thisWeek;
  const end = addDays(week, 6);
  const before = addDays(week, -7);
  const backDays = LOOK_BACK.map((b) => monthsBack(today, b.months));
  const topic = ALL_WEEKS.find((w) => w.start === week);

  const [checkRes, weekRes, workoutRes, readingRes, entryRes, weekEntryRes, finishedRes, setRes, ...backRes] = await Promise.all([
    supabase.from("journal_checks").select("key").eq("user_id", userId),
    supabase.from("journal_weeks").select("*").eq("user_id", userId).in("week", [week, before]),
    supabase.from("journal_workouts").select("*").eq("user_id", userId).gte("day", before).lte("day", end),
    supabase.from("journal_reading").select("*").eq("user_id", userId).gte("day", before).lte("day", end),
    supabase.from("journal_entries").select("*").eq("user_id", userId).order("day", { ascending: false }).order("id", { ascending: false }).limit(3),
    supabase.from("journal_entries").select("*").eq("user_id", userId).gte("day", week).lte("day", end).order("day").order("id"),
    supabase.from("journal_books").select("*").eq("user_id", userId).eq("status", "finished").gte("finished_on", week).lte("finished_on", end),
    supabase.from("journal_settings").select("remind, remind_at").eq("user_id", userId),
    ...backDays.map((d) => supabase.from("journal_entries").select("*").eq("user_id", userId).gte("day", around(d)[0]).lte("day", around(d)[1])),
  ]);
  const done = new Set(rows<{ key: string }>(checkRes).map((c) => c.key));
  const logs = rows<WeekLog>(weekRes);
  const log = logs.find((l) => l.week === week);
  const twoWeeks = { workouts: rows<Workout>(workoutRes), reading: rows<Reading>(readingRes) };
  const workouts = twoWeeks.workouts.filter((w) => w.day >= week);
  const reading = twoWeeks.reading.filter((r) => r.day >= week);
  const weekEntries = rows<Entry>(weekEntryRes);
  const settings: JournalSettings = rows<JournalSettings>(setRes)[0] ?? { remind: false, remind_at: "20:30" };
  const lookBack = LOOK_BACK.flatMap((b, i) => { const e = nearest(rows<Entry>(backRes[i]), backDays[i]); return e ? [{ label: b.label, entry: e }] : []; });
  const entries = rows<Entry>(entryRes);
  const audio = await audioLinks(supabase, [...entries, ...lookBack.map((b) => b.entry)]);
  const sum = (xs: { minutes: number }[]) => xs.reduce((a, x) => a + x.minutes, 0);
  const story = recap({
    entries: weekEntries, workouts, reading, finished: rows<Book>(finishedRes), log,
    last: { workouts: twoWeeks.workouts.length - workouts.length, reading: sum(twoWeeks.reading) - sum(reading), log: logs.find((l) => l.week === before) },
  });
  const quotes = weekEntries.map((e) => ({ e, text: opening(e) })).filter((q) => q.text);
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

      <section className="card" aria-label="Week in review">
        <h2>{week === thisWeek ? "Your week so far" : "Your week in review"}</h2>
        {story.length === 0 && quotes.length === 0 && <p className="small muted" style={{ margin: 0 }}>Nothing logged for this week{week === thisWeek ? " yet. What you log will add up here, ready for Sunday" : ""}.</p>}
        {story.length > 0 && <p style={{ margin: 0, fontSize: 15, lineHeight: 1.6 }}>{story.join(" ")}</p>}
        {quotes.length > 0 && (
          <>
            <strong className="small">In your words</strong>
            <ul className="recap-words">
              {quotes.map(({ e, text }) => <li key={e.id}><span className="log-day">{fmt(e.day, { weekday: "short" })}</span><span>{text}</span></li>)}
            </ul>
          </>
        )}
        {logs.find((l) => l.week === before)?.change_next && <p className="small" style={{ margin: 0 }}><strong>The change you planned:</strong> {logs.find((l) => l.week === before)!.change_next}</p>}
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

      {week === thisWeek && lookBack.length > 0 && (
        <section className="stack" aria-label="Look back">
          <h2 className="group-title" style={{ margin: 0 }}>Look back</h2>
          {lookBack.map(({ label, entry }) => (
            <div key={label} className="stack" style={{ gap: 6 }}>
              <span className="small muted">{label}</span>
              <EntryCard entry={entry} audio={entry.audio_path ? audio[entry.audio_path] : undefined} />
            </div>
          ))}
        </section>
      )}

      {entries.length > 0 && (
        <section className="stack" aria-label="Recent reflections">
          <div className="between" style={{ alignItems: "baseline" }}>
            <h2 className="group-title">Recent reflections</h2>
            <Link href="/journal/reflections" className="small">All reflections ›</Link>
          </div>
          {entries.map((e) => <EntryCard key={e.id} entry={e} audio={e.audio_path ? audio[e.audio_path] : undefined} />)}
        </section>
      )}

      {week === thisWeek && (
        <details className="card entry-drop" id="reminder" open={sp.reminder === "saved"} style={{ scrollMarginTop: 80 }}>
          <summary className="entry-drop-summary"><span><span className="chev" aria-hidden="true">›</span>Evening reminder</span><span className="small muted">{settings.remind ? "On" : "Off"}</span></summary>
          <div className="stack" style={{ marginTop: 10 }}>
            <p className="small muted" style={{ margin: 0 }}>One phone notification a day, and none if you already wrote or recorded something. On Sundays it points you to your week in review.</p>
            <form key={JSON.stringify(settings)} action={saveReminder} className="row">
              <label className="check"><input type="checkbox" name="remind" defaultChecked={settings.remind} /> Remind me at</label>
              <input type="time" name="remind_at" aria-label="Reminder time" defaultValue={settings.remind_at.slice(0, 5)} min="12:00" max="22:30" required />
              <button className="btn" type="submit">Save</button>
              {sp.reminder === "saved" && <span className="small" role="status" style={{ color: "var(--ok)", fontWeight: 600 }}>Saved</span>}
            </form>
            <PushSetup />
          </div>
        </details>
      )}
    </>
  );
}
