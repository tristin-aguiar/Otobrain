// Private calendar link (iCalendar feed) for Apple, Google and Outlook Calendar.
// No sign-in: the long random token in the address is the key, and the
// database function only returns that token owner's entries and the program
// events they can see.

export const dynamic = "force-dynamic";

type Row = {
  uid: string; kind: string; day: string; start_time: string | null; end_time: string | null;
  title: string; details: string | null; location: string | null; path: string;
};

const LABEL: Record<string, string> = {
  case: "Case", todo: "To-do", note: "Note", date: "Date",
  didactics: "Didactics", grand_rounds: "Grand rounds", journal_club: "Journal club", course: "Course", event: "Program",
};

// Escape text and fold long lines as the iCalendar format requires.
const esc = (s: string) => s.replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n");
const fold = (line: string) => {
  const out: string[] = [];
  let rest = line;
  while (rest.length > 74) { out.push(rest.slice(0, 74)); rest = " " + rest.slice(74); }
  out.push(rest);
  return out.join("\r\n");
};
const d8 = (day: string) => day.replace(/-/g, "");
const t6 = (t: string) => t.slice(0, 8).replace(/:/g, "");
const nextDay = (day: string) => { const d = new Date(day + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + 1); return d.toISOString().slice(0, 10); };
const plusHour = (t: string) => { const [h, m] = t.split(":").map(Number); return `${String(Math.min(h + 1, 23)).padStart(2, "0")}:${String(m).padStart(2, "0")}:00`; };

const CHICAGO = [
  "BEGIN:VTIMEZONE", "TZID:America/Chicago",
  "BEGIN:DAYLIGHT", "TZOFFSETFROM:-0600", "TZOFFSETTO:-0500", "TZNAME:CDT", "DTSTART:19700308T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU", "END:DAYLIGHT",
  "BEGIN:STANDARD", "TZOFFSETFROM:-0500", "TZOFFSETTO:-0600", "TZNAME:CST", "DTSTART:19701101T020000", "RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU", "END:STANDARD",
  "END:VTIMEZONE",
];

export async function GET(request: Request, { params }: { params: Promise<{ token: string }> }) {
  const token = (await params).token.replace(/\.ics$/, "");
  if (!/^[A-Za-z0-9_-]{32,}$/.test(token)) return new Response("Not found", { status: 404 });

  const url = process.env.NEXT_PUBLIC_SUPABASE_URL!;
  const key = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!;
  const res = await fetch(`${url}/rest/v1/rpc/calendar_feed`, {
    method: "POST",
    headers: { apikey: key, Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({ token }),
    cache: "no-store",
  });
  if (!res.ok) return new Response("Calendar unavailable", { status: 502 });
  const rows = (await res.json()) as Row[];
  // A wrong or switched-off link gets an empty calendar, same as an empty one.

  const site = new URL(request.url).origin;
  const stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+Z$/, "Z");
  const lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Otobrain//Calendar//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
    "X-WR-CALNAME:Otobrain", "X-WR-TIMEZONE:America/Chicago", "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H", ...CHICAGO];
  for (const r of rows) {
    const link = site + r.path;
    lines.push("BEGIN:VEVENT", `UID:${r.uid}@otobrain`, `DTSTAMP:${stamp}`);
    if (r.start_time) {
      lines.push(`DTSTART;TZID=America/Chicago:${d8(r.day)}T${t6(r.start_time)}`, `DTEND;TZID=America/Chicago:${d8(r.day)}T${t6(r.end_time ?? plusHour(r.start_time))}`);
    } else {
      lines.push(`DTSTART;VALUE=DATE:${d8(r.day)}`, `DTEND;VALUE=DATE:${d8(nextDay(r.day))}`, "TRANSP:TRANSPARENT");
    }
    lines.push(fold(`SUMMARY:${esc(`${LABEL[r.kind] ?? "Entry"}: ${r.title}`)}`));
    if (r.location) lines.push(fold(`LOCATION:${esc(r.location)}`));
    lines.push(fold(`DESCRIPTION:${esc([r.details?.trim(), `Open in Otobrain: ${link}`].filter(Boolean).join("\n\n"))}`), fold(`URL:${link}`), "END:VEVENT");
  }
  lines.push("END:VCALENDAR");

  return new Response(lines.join("\r\n") + "\r\n", {
    headers: {
      "Content-Type": "text/calendar; charset=utf-8",
      "Content-Disposition": 'inline; filename="otobrain.ics"',
      "Cache-Control": "private, max-age=300",
      "X-Robots-Tag": "noindex",
    },
  });
}
