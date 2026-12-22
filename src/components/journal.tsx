import type { SupabaseClient } from "@supabase/supabase-js";
import TranscribeButton from "@/components/TranscribeButton";
import { AUDIO_BUCKET, clock, type Entry } from "@/lib/journal";
import { deleteReflection, toggleCheck, updateReflection } from "@/lib/journal-actions";
import { fmt, todayISO } from "@/lib/dates";

export function Meter({ label, value, target, unit }: { label: string; value: number | null; target: number; unit?: string }) {
  const v = value ?? 0;
  const met = v >= target;
  return (
    <div className="stat">
      <span className="small muted">{label}</span>
      <span><b>{value == null ? "–" : v}</b> <span className="small muted">of {target}{unit ? ` ${unit}` : ""}</span></span>
      <span className="bar" aria-hidden="true"><span style={{ width: `${Math.min(100, (v / target) * 100)}%`, background: met ? "var(--ok)" : "var(--accent)" }} /></span>
    </div>
  );
}

export function Tick({ k, on, label }: { k: string; on: boolean; label: string }) {
  return (
    <form action={toggleCheck.bind(null, k, !on)}>
      <button type="submit" className="tick" aria-pressed={on}>
        <span className={"cal-check" + (on ? " on" : "")} aria-hidden="true">{on ? "✓" : ""}</span>
        <span>{label}</span>
      </button>
    </form>
  );
}

export function DeleteForm({ action, what }: { action: () => Promise<void>; what: string }) {
  return (
    <form action={action} className="row" style={{ borderTop: "1px solid var(--line)", paddingTop: 12 }}>
      <label className="check" style={{ fontSize: 13 }}><input type="checkbox" required /> Yes, delete this {what}</label>
      <button className="btn btn-danger btn-sm" type="submit">Delete</button>
    </form>
  );
}

// Recordings are private files; each page load gets links that expire after 2 hours.
export async function audioLinks(supabase: SupabaseClient, entries: Entry[]): Promise<Record<string, string>> {
  const paths = entries.map((e) => e.audio_path).filter((p): p is string => !!p);
  if (!paths.length) return {};
  const { data } = await supabase.storage.from(AUDIO_BUCKET).createSignedUrls(paths, 7200);
  return Object.fromEntries((data || []).filter((d) => d.path && d.signedUrl).map((d) => [d.path!, d.signedUrl!]));
}

export function EntryCard({ entry, audio, editable }: { entry: Entry; audio?: string; editable?: boolean }) {
  return (
    <article className="card" id={`e${entry.id}`} style={{ scrollMarginTop: 80 }}>
      <div className="row">
        <strong style={{ fontSize: 14 }}>{fmt(entry.day, { weekday: "long", month: "long", day: "numeric" })}</strong>
        {entry.audio_path && <span className="tag tag-plain">Voice{entry.audio_seconds ? ` ${clock(entry.audio_seconds)}` : ""}</span>}
      </div>
      {entry.prompt && <span className="small muted">{entry.prompt}</span>}
      {entry.audio_path && (audio
        ? <audio controls preload="none" src={audio} style={{ width: "100%" }} aria-label={`Recording from ${entry.day}`} />
        : <div className="warn">The recording couldn&apos;t be loaded. Reload the page to try again.</div>)}
      {entry.audio_path && (entry.transcript
        ? <p style={{ margin: 0, whiteSpace: "pre-line", fontSize: 15, lineHeight: 1.6 }}>{entry.transcript}</p>
        : audio && <TranscribeButton id={entry.id} audio={audio} />)}
      {entry.audio_path && entry.body && <span className="small muted">Notes</span>}
      {entry.body && <p style={{ margin: 0, whiteSpace: "pre-line", fontSize: 15, lineHeight: 1.6 }}>{entry.body}</p>}
      {editable && (
        <details>
          <summary className="res-summary small">Edit or delete</summary>
          <form key={entry.transcript} action={updateReflection.bind(null, entry.id)} className="stack" style={{ margin: "8px 0 12px" }}>
            {entry.audio_path && (
              <label className="field">
                What you said
                <textarea name="transcript" rows={6} defaultValue={entry.transcript} maxLength={40000} />
              </label>
            )}
            <label className="field">
              {entry.audio_path ? "Notes on this recording" : "Reflection"}
              <textarea name="body" rows={5} defaultValue={entry.body} maxLength={20000} required={!entry.audio_path} />
            </label>
            <div className="row">
              <label className="field">Day<input type="date" name="day" defaultValue={entry.day} max={todayISO()} required /></label>
              <button className="btn" type="submit" style={{ alignSelf: "flex-end" }}>Save changes</button>
            </div>
          </form>
          <DeleteForm action={deleteReflection.bind(null, entry.id)} what={entry.audio_path ? "reflection and its recording" : "reflection"} />
        </details>
      )}
    </article>
  );
}
