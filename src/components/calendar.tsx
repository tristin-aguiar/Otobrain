import Link from "next/link";
import { addItem, toggleDone, updateItem } from "@/lib/calendar-actions";
import { KINDS, KIND_LABEL, REMIND_CHOICES, SIDES, type CalendarItem, type CalendarKind } from "@/lib/calendar";
import { timeRange } from "@/lib/program-events";

export function KindTag({ kind }: { kind: CalendarKind }) {
  return <span className={"cal-kind cal-kind-" + kind}>{KIND_LABEL[kind]}</span>;
}

// One entry as a row: a to-do gets a tick box, a case opens its prep page.
export function ItemRow({ item, returnTo }: { item: CalendarItem; returnTo: string }) {
  return (
    <li className="cal-item">
      {item.kind === "todo" ? (
        <form action={toggleDone.bind(null, item.id, !item.done, returnTo)}>
          <button type="submit" className={"cal-check" + (item.done ? " on" : "")} aria-label={item.done ? `Mark "${item.title}" not done` : `Mark "${item.title}" done`}>
            {item.done && (
              <svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.5l2.2 2.2 4.8-5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" /></svg>
            )}
          </button>
        </form>
      ) : (
        <KindTag kind={item.kind} />
      )}
      <Link href={`/calendar/${item.id}`} className={"cal-item-title" + (item.done ? " done-text" : "")}>
        {item.start_time && <span className="cal-time">{timeRange(item)}</span>}
        {item.title}
        {item.kind === "case" && (item.side || item.attending) && (
          <span className="muted small"> · {[item.side, item.attending].filter(Boolean).join(" · ")}</span>
        )}
      </Link>
      {item.remind && <span className="cal-bell" title="Reminder on" aria-label="Reminder on"><svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M5 8a5 5 0 0 1 10 0c0 4 1.5 5.5 1.5 5.5h-13S5 12 5 8z" /><path d="M8.5 16.5a1.6 1.6 0 0 0 3 0" /></svg></span>}
      {item.kind === "case" && <Link href={`/calendar/${item.id}#read-up`} className="small cal-prep">Prep ›</Link>}
    </li>
  );
}

// Add or edit form. Case fields show for every type but only count for cases.
export function ItemForm({ item, day, returnTo, compact }: { item?: CalendarItem; day: string; returnTo?: string; compact?: boolean }) {
  const action = item ? updateItem.bind(null, item.id) : addItem;
  return (
    <form action={action} className="stack cal-form" style={{ gap: 10 }}>
      {returnTo && <input type="hidden" name="return" value={returnTo} />}
      <div className="cal-form-row">
        <label className="field" style={{ flex: "1 1 140px" }}>
          Type
          <select name="kind" defaultValue={item?.kind ?? "case"}>
            {KINDS.map((k) => <option key={k.value} value={k.value}>{k.label}</option>)}
          </select>
        </label>
        <label className="field" style={{ flex: "1 1 150px" }}>
          Date
          <input type="date" name="day" defaultValue={item?.day ?? day} required />
        </label>
      </div>
      <div className="cal-form-row">
        <label className="field" style={{ flex: "1 1 120px" }}>
          Starts (optional)
          <input type="time" name="start_time" step={300} defaultValue={item?.start_time?.slice(0, 5) ?? ""} />
        </label>
        <label className="field" style={{ flex: "1 1 120px" }}>
          Ends (optional)
          <input type="time" name="end_time" step={300} defaultValue={item?.end_time?.slice(0, 5) ?? ""} />
        </label>
      </div>
      <p className="small muted" style={{ margin: "-4px 0 0" }}>Leave the times empty for an all-day entry.</p>
      <div className="cal-remind">
        <label className="check" style={{ alignItems: "center", minHeight: 0 }}>
          <input type="checkbox" name="remind_on" value="1" defaultChecked={!!item?.remind} /> Remind me
        </label>
        <select name="remind" defaultValue={item?.remind ?? "night"} aria-label="When to remind me">
          {REMIND_CHOICES.map((r) => <option key={r.value} value={r.value}>{r.label}</option>)}
        </select>
        <Link href="/calendar/settings" className="small">Email and phone settings</Link>
      </div>
      <label className="field">
        Title
        <input name="title" defaultValue={item?.title ?? ""} required maxLength={200} placeholder="Procedure, task or event, e.g. FESS (revision)" />
      </label>
      <div className="cal-form-row">
        <label className="field" style={{ flex: "1 1 140px" }}>
          Side (cases)
          <select name="side" defaultValue={item?.side ?? ""}>
            <option value="">Not set</option>
            {SIDES.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
        </label>
        <label className="field" style={{ flex: "1 1 140px" }}>
          Attending initials (cases)
          <input name="attending" defaultValue={item?.attending ?? ""} maxLength={10} placeholder="e.g. JS" autoCapitalize="characters" />
        </label>
      </div>
      {!compact && (
        <label className="field">
          Notes
          <textarea name="details" rows={item ? 6 : 3} defaultValue={item?.details ?? ""} maxLength={5000} placeholder="Key anatomy from imaging, what the attending wants, a checklist (one item per line)…" />
        </label>
      )}
      <p className="small muted" style={{ margin: 0 }}>Only you can see your calendar. No patient names, MRNs, dates of birth or photos.</p>
      <div className="row">
        <button type="submit" className="btn btn-primary">{item ? "Save changes" : "Add to calendar"}</button>
        {!item && <button type="submit" name="open" value="1" className="btn">Add and prep this case</button>}
      </div>
    </form>
  );
}

// One line to add an entry to the open day; the full form is one tap away.
export function QuickAdd({ day, returnTo, moreHref }: { day: string; returnTo: string; moreHref: string }) {
  return (
    <form action={addItem} className="cal-quick" aria-label="Quick add">
      <input type="hidden" name="day" value={day} />
      <input type="hidden" name="return" value={returnTo} />
      <div className="cal-quick-row">
        <select name="kind" defaultValue="case" aria-label="Type">
          {KINDS.map((k) => <option key={k.value} value={k.value}>{k.label}</option>)}
        </select>
        <input type="time" name="start_time" step={300} aria-label="Start time (optional)" />
      </div>
      <div className="cal-quick-row">
        <input name="title" required maxLength={200} placeholder="Add a case, to-do or note…" aria-label="Title" autoFocus />
        <button type="submit" className="btn btn-primary btn-sm">Add</button>
      </div>
      <Link href={moreHref} className="small">More options: end time, side, attending, notes, reminder</Link>
    </form>
  );
}
