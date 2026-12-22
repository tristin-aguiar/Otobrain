import Link from "next/link";
import { addEvent, updateEvent } from "@/lib/program-actions";
import { EVENT_KINDS, EVENT_LABEL, timeRange, type ProgramEvent } from "@/lib/program-events";

export function EventTag({ kind }: { kind: ProgramEvent["kind"] }) {
  return <span className="cal-kind cal-kind-program">{EVENT_LABEL[kind]}</span>;
}

// A shared program event as a row in the day panel, week view or Home.
export function EventRow({ event }: { event: ProgramEvent }) {
  const when = timeRange(event);
  return (
    <li className="cal-item">
      <EventTag kind={event.kind} />
      <Link href={`/calendar/event/${event.id}`} className="cal-item-title">
        {when && <span className="cal-time">{when}</span>}
        {event.title}
        {event.location && <span className="muted small"> · {event.location}</span>}
      </Link>
      <Link href={`/calendar/event/${event.id}#materials`} className="small cal-prep">Materials ›</Link>
    </li>
  );
}

// Admin form to add or edit a program event.
export function EventForm({ event, day, program }: { event?: ProgramEvent; day: string; program: string | null }) {
  const action = event ? updateEvent.bind(null, event.id) : addEvent;
  const everyone = event ? event.program === null : !program;
  return (
    <form action={action} className="stack cal-form" style={{ gap: 10 }}>
      <div className="cal-form-row">
        <label className="field" style={{ flex: "1 1 150px" }}>
          Type
          <select name="kind" defaultValue={event?.kind ?? "didactics"}>
            {EVENT_KINDS.map((k) => <option key={k.value} value={k.value}>{k.label}</option>)}
          </select>
        </label>
        <label className="field" style={{ flex: "1 1 150px" }}>
          Date
          <input type="date" name="day" defaultValue={event?.day ?? day} required />
        </label>
      </div>
      <label className="field">
        Title
        <input name="title" defaultValue={event?.title ?? ""} required maxLength={200} placeholder="e.g. Thyroid nodules: workup and surgery" />
      </label>
      <div className="cal-form-row">
        <label className="field" style={{ flex: "1 1 110px" }}>
          Starts
          <input type="time" name="start_time" defaultValue={event?.start_time?.slice(0, 5) ?? ""} />
        </label>
        <label className="field" style={{ flex: "1 1 110px" }}>
          Ends
          <input type="time" name="end_time" defaultValue={event?.end_time?.slice(0, 5) ?? ""} />
        </label>
        <label className="field" style={{ flex: "2 1 180px" }}>
          Location
          <input name="location" defaultValue={event?.location ?? ""} maxLength={200} placeholder="e.g. Conference room B or Zoom" />
        </label>
      </div>
      <label className="field">
        Details
        <textarea name="details" rows={3} defaultValue={event?.details ?? ""} maxLength={5000} placeholder="Presenter, topic outline, what to read beforehand…" />
      </label>
      <fieldset className="field" style={{ border: 0, padding: 0, margin: 0 }}>
        <legend style={{ marginBottom: 4 }}>Who sees this</legend>
        <div className="stack" style={{ gap: 2 }}>
          {program && (
            <label className="check"><input type="radio" name="audience" value="program" defaultChecked={!everyone} /> {program} residents</label>
          )}
          <label className="check"><input type="radio" name="audience" value="everyone" defaultChecked={everyone} /> Everyone on Otobrain</label>
        </div>
      </fieldset>
      <div className="row">
        <button type="submit" className="btn btn-primary">{event ? "Save changes" : "Add and attach materials"}</button>
      </div>
    </form>
  );
}
