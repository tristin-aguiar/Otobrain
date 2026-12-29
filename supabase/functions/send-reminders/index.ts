// send-reminders: emails and phone notifications for calendar entries whose
// reminder is due, and My Journal's evening nudge. Run every minute by pg_cron
// (migration 0017), which calls it with the x-cron-secret header. A signed-in user can also call it with
// { "test": true } to get a test notification on their own devices.
//
// In Vault, read through public.reminder_secret() (service role only):
//   reminders_cron_secret    shared with the cron job
//   reminders_vapid_private  phone notifications (public key is in src/lib/push.ts)
// Edge Function secrets (Supabase dashboard > Edge Functions > Secrets):
//   RESEND_API_KEY       email; reminders skip email until it is set
//   REMINDER_FROM        e.g. "Otobrain <reminders@yourdomain.com>"
//   SITE_URL             optional, defaults to https://otobrain.vercel.app
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.

import { createClient } from "jsr:@supabase/supabase-js@2";
import webpush from "npm:web-push@3.6.7";

const env = (k: string) => Deno.env.get(k) ?? "";
const SITE = env("SITE_URL") || "https://otobrain.vercel.app";
const VAPID_PUBLIC = "BHQjKvXvknMztZipedeE-zmD-T_s2vc9N3ofxEYDCrFgnj4qzwbGKhRdUHc0C78z-bCUe9UeP22iFCqXdE4S5fo";
const db = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
// Vault secrets, loaded once per warm instance.
let secrets: Promise<{ cron: string; vapid: string }> | null = null;
const loadSecrets = () => (secrets ??= (async () => {
  const get = async (name: string) => ((await db.rpc("reminder_secret", { secret_name: name })).data as string | null) ?? "";
  const [cron, vapid] = await Promise.all([get("reminders_cron_secret"), get("reminders_vapid_private")]);
  if (vapid) webpush.setVapidDetails(SITE, VAPID_PUBLIC, vapid);
  if (!cron) secrets = null; // try again next call
  return { cron, vapid };
})());

type Item = { id: number; user_id: string; kind: string; day: string; title: string; start_time: string | null; end_time: string | null };
type Note = { title: string; body: string; url: string; tag: string };

const LABEL: Record<string, string> = { case: "Case", todo: "To-do", note: "Note", date: "Date" };
const chicagoToday = () => new Date().toLocaleDateString("en-CA", { timeZone: "America/Chicago" });
const time12 = (t: string) => { const [h, m] = t.split(":").map(Number); return `${((h + 11) % 12) + 1}:${String(m).padStart(2, "0")} ${h < 12 ? "AM" : "PM"}`; };
function when(i: Item) {
  const today = chicagoToday();
  const tmr = new Date(today + "T12:00:00Z"); tmr.setUTCDate(tmr.getUTCDate() + 1);
  const d = i.day === today ? "Today" : i.day === tmr.toISOString().slice(0, 10) ? "Tomorrow"
    : new Date(i.day + "T12:00:00Z").toLocaleDateString("en-US", { weekday: "long", month: "short", day: "numeric", timeZone: "UTC" });
  if (!i.start_time) return `${d}, all day`;
  return `${d}, ${time12(i.start_time)}${i.end_time ? " – " + time12(i.end_time) : ""}`;
}
const noteFor = (i: Item): Note => ({
  title: `${LABEL[i.kind] ?? "Reminder"}: ${i.title}`,
  body: when(i),
  url: i.kind === "case" ? `/calendar/${i.id}#read-up` : `/calendar/${i.id}`,
  tag: `item-${i.id}`,
});

const escHtml = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));

async function sendEmail(to: string, n: Note) {
  if (!env("RESEND_API_KEY") || !env("REMINDER_FROM")) return false;
  const link = SITE + n.url;
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env("RESEND_API_KEY")}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: env("REMINDER_FROM"), to: [to], subject: `${n.title} · ${n.body}`,
      text: `${n.title}\n${n.body}\n\nOpen in Otobrain: ${link}\n\nTurn reminders off in Otobrain > My calendar > Settings.`,
      html: `<div style="font-family:system-ui,sans-serif;font-size:15px;line-height:1.5;color:#17212B">
<p style="margin:0 0 4px;font-weight:600">${escHtml(n.title)}</p><p style="margin:0 0 16px;color:#5A6570">${escHtml(n.body)}</p>
<p style="margin:0 0 24px"><a href="${link}" style="display:inline-block;padding:10px 16px;border-radius:8px;background:#0E6B6B;color:#fff;text-decoration:none;font-weight:600">Open in Otobrain</a></p>
<p style="margin:0;font-size:12px;color:#5A6570">Turn reminders off in Otobrain &gt; My calendar &gt; Settings.</p></div>`,
    }),
  });
  return res.ok;
}

async function sendPush(userId: string, n: Note) {
  if (!(await loadSecrets()).vapid) return 0;
  const { data: subs, error } = await db.from("push_subscriptions").select("id, endpoint, p256dh, auth").eq("user_id", userId);
  if (error) throw error;
  let sent = 0;
  for (const s of subs ?? []) {
    try {
      await webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, JSON.stringify(n), { TTL: 3600 });
      sent++;
    } catch (e) {
      const code = (e as { statusCode?: number }).statusCode;
      if (code === 404 || code === 410) await db.from("push_subscriptions").delete().eq("id", s.id); // device unsubscribed
    }
  }
  return sent;
}

async function settingsFor(userId: string) {
  const { data, error } = await db.from("calendar_settings").select("email_reminders, push_reminders").eq("user_id", userId).maybeSingle();
  if (error) throw error;
  return { email: data?.email_reminders ?? true, push: data?.push_reminders ?? true };
}

async function runDue() {
  const now = new Date();
  const oldest = new Date(now.getTime() - 6 * 3600_000); // don't send reminders more than 6 hours late
  const { data: due, error: dueError } = await db.from("calendar_items")
    .select("id").is("reminded_at", null).eq("done", false)
    .lte("remind_at", now.toISOString()).gte("remind_at", oldest.toISOString()).limit(200);
  if (dueError) throw dueError;
  if (!due?.length) return { due: 0 };
  // Claim the rows first so an overlapping run can't send them twice.
  const { data: claimed, error: claimError } = await db.from("calendar_items")
    .update({ reminded_at: now.toISOString() }).in("id", due.map((d) => d.id)).is("reminded_at", null)
    .select("id, user_id, kind, day, title, start_time, end_time");
  if (claimError) throw claimError;
  let emails = 0, pushes = 0;
  const emailOf = new Map<string, string | null>();
  for (const i of (claimed ?? []) as Item[]) {
    const s = await settingsFor(i.user_id);
    const n = noteFor(i);
    if (s.push) pushes += await sendPush(i.user_id, n);
    if (s.email) {
      if (!emailOf.has(i.user_id)) emailOf.set(i.user_id, (await db.auth.admin.getUserById(i.user_id)).data.user?.email ?? null);
      const to = emailOf.get(i.user_id);
      if (to && (await sendEmail(to, n))) emails++;
    }
  }
  return { due: claimed?.length ?? 0, emails, pushes };
}

// My Journal's evening nudge. The database decides who is due and marks them.
async function runJournal() {
  const { data, error } = await db.rpc("claim_journal_reminders");
  if (error) throw error;
  let pushes = 0;
  for (const r of (data ?? []) as { user_id: string; sunday: boolean }[]) {
    pushes += await sendPush(r.user_id, r.sunday
      ? { title: "Your week in review is ready", body: "Take five minutes for your Sunday check-in.", url: "/journal#check-in", tag: "journal" }
      : { title: "How was today?", body: "Talk for a minute, or write one line.", url: "/journal", tag: "journal" });
  }
  return { due: data?.length ?? 0, pushes };
}

// The test button calls this from the browser, which needs CORS headers.
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405, headers: CORS });
  const { cron } = await loadSecrets();
  if (cron && req.headers.get("x-cron-secret") === cron) {
    // One failing must not stop the other.
    const [calendar, journal] = await Promise.allSettled([runDue(), runJournal()]);
    for (const r of [calendar, journal]) if (r.status === "rejected") console.error(r.reason);
    return Response.json({ calendar, journal }, { status: calendar.status === "rejected" || journal.status === "rejected" ? 500 : 200 });
  }
  // Test from Calendar settings: the signed-in user's own devices only.
  const jwt = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
  const body = await req.json().catch(() => ({}));
  if (jwt && body?.test) {
    const { data } = await db.auth.getUser(jwt);
    if (!data.user) return new Response("Unauthorized", { status: 401, headers: CORS });
    const pushes = await sendPush(data.user.id, { title: "Otobrain test", body: "Notifications are working on this device.", url: "/calendar/settings", tag: "test" });
    return Response.json({ pushes }, { headers: CORS });
  }
  return new Response("Unauthorized", { status: 401, headers: CORS });
});
