// Plain calendar dates as "YYYY-MM-DD" strings, done in UTC so there are no
// time-zone surprises. "Today" is today in Chicago, where the program is.

export const todayISO = () => new Date().toLocaleDateString("en-CA", { timeZone: "America/Chicago" });

export const isISODate = (s?: string | null): s is string => !!s && /^\d{4}-\d{2}-\d{2}$/.test(s) && !isNaN(Date.parse(s + "T00:00:00Z"));

const toDate = (iso: string) => new Date(iso + "T00:00:00Z");
const toISO = (d: Date) => d.toISOString().slice(0, 10);

export const addDays = (iso: string, n: number) => {
  const d = toDate(iso);
  d.setUTCDate(d.getUTCDate() + n);
  return toISO(d);
};

export const addMonths = (iso: string, n: number) => {
  const d = toDate(iso);
  d.setUTCDate(1);
  d.setUTCMonth(d.getUTCMonth() + n);
  return toISO(d);
};

// Weeks start on Monday.
export const startOfWeek = (iso: string) => {
  const dow = (toDate(iso).getUTCDay() + 6) % 7;
  return addDays(iso, -dow);
};

export const startOfMonth = (iso: string) => iso.slice(0, 8) + "01";

// The 5 or 6 Monday-to-Sunday weeks that cover a month.
export function monthGrid(iso: string): string[][] {
  const first = startOfMonth(iso);
  const month = first.slice(0, 7);
  let cur = startOfWeek(first);
  const weeks: string[][] = [];
  do {
    weeks.push(Array.from({ length: 7 }, (_, i) => addDays(cur, i)));
    cur = addDays(cur, 7);
  } while (cur.slice(0, 7) === month);
  return weeks;
}

export const fmt = (iso: string, opts: Intl.DateTimeFormatOptions) =>
  toDate(iso).toLocaleDateString("en-US", { ...opts, timeZone: "UTC" });

export const WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
