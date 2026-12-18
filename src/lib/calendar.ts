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
  resources: CalendarResource[];
};

export const KINDS: { value: CalendarKind; label: string; hint: string }[] = [
  { value: "case", label: "Case", hint: "e.g. FESS, revision, right" },
  { value: "todo", label: "To-do", hint: "e.g. Read Cummings ch. 9" },
  { value: "note", label: "Note", hint: "Anything to remember" },
  { value: "date", label: "Important date", hint: "e.g. In-service exam" },
];
export const KIND_LABEL: Record<CalendarKind, string> = { case: "Case", todo: "To-do", note: "Note", date: "Date" };
export const SIDES = ["Left", "Right", "Bilateral", "Midline"];
