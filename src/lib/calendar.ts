export type CalendarKind = "case" | "todo" | "note" | "date";
export type CalendarResource = { label: string; url: string };
export type CalendarItem = {
  id: number;
  kind: CalendarKind;
  day: string;
  title: string;
  details: string;
  side: string | null;
  attending: string | null;
  done: boolean;
  start_time: string | null; // "07:30:00"; null = all day
  end_time: string | null;
  resources: CalendarResource[];
  remind: RemindChoice | null;
  remind_at: string | null;
};

export type RemindChoice = "15m" | "1h" | "night" | "morning";
export const REMIND_CHOICES: { value: RemindChoice; label: string }[] = [
  { value: "15m", label: "15 minutes before" },
  { value: "1h", label: "1 hour before" },
  { value: "night", label: "The night before (8 PM)" },
  { value: "morning", label: "The morning of (6 AM)" },
];

export const KINDS: { value: CalendarKind; label: string; hint: string }[] = [
  { value: "case", label: "Case", hint: "e.g. FESS, revision, right" },
  { value: "todo", label: "To-do", hint: "e.g. Read Cummings ch. 9" },
  { value: "note", label: "Note", hint: "Anything to remember" },
  { value: "date", label: "Important date", hint: "e.g. In-service exam" },
];
export const KIND_LABEL: Record<CalendarKind, string> = { case: "Case", todo: "To-do", note: "Note", date: "Date" };
// All-day entries first, then by start time.
export const byTime = <T extends { start_time: string | null }>(a: T, b: T) =>
  (a.start_time ?? "") < (b.start_time ?? "") ? -1 : (a.start_time ?? "") > (b.start_time ?? "") ? 1 : 0;

// "07:30:00" -> "7:30a", for month-grid chips.
export const shortTime = (t: string | null) => {
  if (!t) return "";
  const [h, m] = t.split(":").map(Number);
  return `${((h + 11) % 12) + 1}${m ? ":" + String(m).padStart(2, "0") : ""}${h < 12 ? "a" : "p"}`;
};

export const SIDES = ["Left", "Right", "Bilateral", "Midline"];
