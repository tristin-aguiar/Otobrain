import type { Book, Entry, WeekLog, Workout } from "@/lib/journal";
import { addDays } from "@/lib/dates";

const count = (n: number, one: string, many = one + "s") => `${n} ${n === 1 ? one : many}`;
const list = (xs: string[]) => xs.length < 2 ? xs.join("") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`;
const minutes = (xs: { minutes: number }[]) => xs.reduce((a, x) => a + x.minutes, 0);

// What an entry says: typed words first, then the recording's text.
export const words = (e: Entry) => [e.body, e.transcript].filter(Boolean).join("\n");

// The opening of an entry, cut at a sentence or word.
export function opening(e: Entry, max = 180) {
  const text = words(e).replace(/\s+/g, " ").trim();
  if (text.length <= max) return text;
  const cut = text.slice(0, max);
  const stop = Math.max(cut.lastIndexOf(". "), cut.lastIndexOf("! "), cut.lastIndexOf("? "));
  return stop > max / 3 ? cut.slice(0, stop + 1) : cut.slice(0, cut.lastIndexOf(" ") > 0 ? cut.lastIndexOf(" ") : max) + "…";
}

export type WeekData = { entries: Entry[]; workouts: Workout[]; reading: { minutes: number }[]; finished: Book[]; log?: WeekLog; last: { workouts: number; reading: number; log?: WeekLog } };

// The week in a few plain sentences, built only from what was logged.
export function recap(w: WeekData): string[] {
  const out: string[] = [];
  const more = (now: number, then: number, unit: string) => !then ? "" : now === then ? ", as many as the week before" : `, ${Math.abs(now - then)}${unit} ${now > then ? "more" : "fewer"} than the week before`;
  if (w.entries.length) {
    const days = new Set(w.entries.map((e) => e.day)).size;
    const spoken = w.entries.filter((e) => e.audio_path).length;
    out.push(`You reflected on ${count(days, "day")}${spoken ? `, ${spoken === 1 ? "once" : `${spoken} times`} out loud` : ""}.`);
  }
  if (w.workouts.length) {
    const kinds = (["strength", "cardio", "other"] as const).map((k) => [k, w.workouts.filter((x) => x.kind === k).length] as const).filter(([, n]) => n);
    out.push(`You did ${count(w.workouts.length, "workout")} (${list(kinds.map(([k, n]) => `${n} ${k}`))}; ${minutes(w.workouts)} minutes)${more(w.workouts.length, w.last.workouts, "")}.`);
  }
  if (w.reading.length) out.push(`You read for ${minutes(w.reading)} minutes${more(minutes(w.reading), w.last.reading, "")}.`);
  if (w.finished.length) out.push(`You finished ${list(w.finished.map((b) => b.title))}.`);
  if (w.log?.study_hours != null) out.push(`You studied for ${count(w.log.study_hours, "hour")}.`);
  if (w.log?.energy != null && w.last.log?.energy != null && w.log.energy !== w.last.log.energy) out.push(`Your energy went from ${w.last.log.energy} to ${w.log.energy} out of 5.`);
  return out;
}

export function bookPost(b: Book) {
  const by = b.author ? ` by ${b.author}` : "";
  return [
    b.status === "finished" ? `Just finished ${b.title}${by}.` : `Reading ${b.title}${by}.`,
    b.rating ? `${"★".repeat(b.rating)}${"☆".repeat(5 - b.rating)}` : "",
    b.review,
    b.takeaway && `The idea I'm keeping: ${b.takeaway}`,
  ].filter(Boolean).join("\n\n");
}

export function workoutPost(w: Workout, nth: number, target: number) {
  return [
    `${w.title}: ${w.minutes} minutes${w.miles ? `, ${w.miles} miles` : ""}.`,
    w.notes,
    w.effort ? `Effort: ${w.effort} out of 5.` : "",
    `Workout ${nth}${nth <= target ? ` of ${target}` : ""} this week on the road to ENT intern year.`,
  ].filter(Boolean).join("\n\n");
}

// The same date n months back, or that month's last day (March 31 gives February 28).
export function monthsBack(iso: string, n: number) {
  const [y, m, d] = iso.split("-").map(Number);
  const last = new Date(Date.UTC(y, m - n, 0)).getUTCDate();
  return new Date(Date.UTC(y, m - 1 - n, Math.min(d, last))).toISOString().slice(0, 10);
}

export const LOOK_BACK = [{ label: "A month ago", months: 1 }, { label: "A year ago", months: 12 }];
export const around = (day: string) => [addDays(day, -3), addDays(day, 3)] as const;
// Not every day gets an entry, so take the closest one within three days.
export const nearest = (entries: Entry[], day: string) =>
  [...entries].sort((a, b) => Math.abs(Date.parse(a.day) - Date.parse(day)) - Math.abs(Date.parse(b.day) - Date.parse(day)))[0];
