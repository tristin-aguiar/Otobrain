import Link from "next/link";
import { headers } from "next/headers";
import { getSessionProfile } from "@/lib/supabase/server";
import PushSetup from "@/components/PushSetup";
import CopyButton from "@/components/CopyButton";
import { newFeedLink, removeFeedLink, setEmailReminders, setPushReminders } from "@/lib/calendar-settings-actions";

export const metadata = { title: "Calendar settings" };

// A setting's state, and one button that flips it.
function Toggle({ on, action }: { on: boolean; action: () => Promise<void> }) {
  return (
    <form action={action} className="row" style={{ gap: 8, flex: "none" }}>
      <span className={"tag " + (on ? "tag-shared" : "tag-plain")}>{on ? "On" : "Off"}</span>
      <button type="submit" className="btn btn-sm">{on ? "Turn off" : "Turn on"}</button>
    </form>
  );
}

export default async function CalendarSettingsPage() {
  const { supabase, user } = await getSessionProfile();
  const { data } = await supabase.from("calendar_settings").select("*").eq("user_id", user!.id).maybeSingle();
  const s = { email_reminders: true, push_reminders: true, feed_token: null as string | null, ...(data || {}) };
  const h = await headers();
  const host = h.get("x-forwarded-host") ?? h.get("host") ?? "otobrain.vercel.app";
  const feed = s.feed_token ? `https://${host}/api/calendar/${s.feed_token}.ics` : null;

  return (
    <div className="home" style={{ maxWidth: 680 }}>
      <Link href="/calendar" className="small" style={{ minHeight: 44, display: "inline-flex", alignItems: "center" }}>← My calendar</Link>
      <h1 className="page-title">Calendar settings</h1>

      <section className="card" aria-labelledby="rem">
        <h2 id="rem">Reminders</h2>
        <p className="small muted" style={{ margin: 0 }}>Tick <b>Remind me</b> on any entry and choose when. Reminders show the entry&apos;s title and time only.</p>

        <div className="between" style={{ alignItems: "center", gap: 12, borderTop: "1px solid var(--line)", paddingTop: 12 }}>
          <div className="stack" style={{ gap: 2 }}>
            <span style={{ fontWeight: 600 }}>Email</span>
            <span className="small muted">Sent to {user?.email}</span>
          </div>
          <Toggle on={s.email_reminders} action={setEmailReminders.bind(null, !s.email_reminders)} />
        </div>

        <div className="stack" style={{ gap: 8, borderTop: "1px solid var(--line)", paddingTop: 12 }}>
          <div className="between" style={{ alignItems: "center", gap: 12 }}>
            <div className="stack" style={{ gap: 2 }}>
              <span style={{ fontWeight: 600 }}>Phone notifications</span>
              <span className="small muted">Turn on once on each phone or computer you use.</span>
            </div>
            <Toggle on={s.push_reminders} action={setPushReminders.bind(null, !s.push_reminders)} />
          </div>
          {s.push_reminders && <PushSetup />}
        </div>
      </section>

      <section className="card" aria-labelledby="feed">
        <h2 id="feed">Show Otobrain in your phone&apos;s calendar</h2>
        <p className="small muted" style={{ margin: 0 }}>
          A private link that Apple Calendar, Google Calendar or Outlook can subscribe to. It shows your entries and your program&apos;s events next to the rest of your schedule. Changes reach Apple Calendar within a few hours and Google Calendar within about a day.
        </p>
        {feed ? (
          <>
            <div className="row" style={{ gap: 8, alignItems: "center" }}>
              <code style={{ flex: 1, minWidth: 0, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap", fontSize: 12, padding: "8px 10px", background: "var(--chip)", borderRadius: 6 }}>{feed}</code>
              <CopyButton text={feed} />
            </div>
            <div className="row" style={{ gap: 8 }}>
              <a className="btn btn-sm btn-primary" href={feed.replace(/^https:/, "webcal:")}>Add to Apple Calendar</a>
              <a className="btn btn-sm" href={`https://calendar.google.com/calendar/r?cid=${encodeURIComponent(feed.replace(/^https:/, "webcal:"))}`} target="_blank" rel="noreferrer">Add to Google Calendar</a>
            </div>
            <ul className="small muted" style={{ margin: 0, paddingLeft: 18 }}>
              <li>Keep this link to yourself: anyone who has it can see your calendar.</li>
              <li>If it gets out, make a new link. The old one stops working at once.</li>
            </ul>
            <div className="row" style={{ gap: 8 }}>
              <form action={newFeedLink}><button type="submit" className="btn btn-sm">Make a new link</button></form>
              <form action={removeFeedLink}><button type="submit" className="btn btn-sm">Turn off the link</button></form>
            </div>
          </>
        ) : (
          <form action={newFeedLink}><button type="submit" className="btn btn-primary">Create my calendar link</button></form>
        )}
      </section>
    </div>
  );
}
