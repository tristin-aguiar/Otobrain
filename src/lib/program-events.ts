// Program events: residency dates an admin shares with every resident.
export type EventKind = "didactics" | "grand_rounds" | "journal_club" | "course" | "event";
export type ProgramEvent = {
  id: number;
  kind: EventKind;
  day: string;
  start_time: string | null;
  end_time: string | null;
  title: string;
  location: string | null;
  details: string;
  program: string | null;
};
export type EventMaterial = {
  id: number;
  event_id: number;
  kind: "file" | "link" | "article";
  title: string;
  citation: string | null;
  url: string | null;
  file_path: string | null;
  file_name: string | null;
};

export const EVENT_KINDS: { value: EventKind; label: string }[] = [
  { value: "didactics", label: "Didactics" },
  { value: "grand_rounds", label: "Grand rounds" },
  { value: "journal_club", label: "Journal club" },
  { value: "course", label: "Course" },
  { value: "event", label: "Program event" },
];
export const EVENT_LABEL: Record<EventKind, string> = Object.fromEntries(EVENT_KINDS.map((k) => [k.value, k.label])) as Record<EventKind, string>;

// "07:30:00" -> "7:30 AM"
export function fmtTime(t: string | null) {
  if (!t) return "";
  const [h, m] = t.split(":").map(Number);
  return `${((h + 11) % 12) + 1}:${String(m).padStart(2, "0")} ${h < 12 ? "AM" : "PM"}`;
}
export const timeRange = (e: Pick<ProgramEvent, "start_time" | "end_time">) =>
  [fmtTime(e.start_time), fmtTime(e.end_time)].filter(Boolean).join(" – ");

export const MATERIAL_ACCEPT = ".pdf,.ppt,.pptx,.doc,.docx,.xls,.xlsx,.png,.jpg,.jpeg,.mp4";
export const MATERIAL_MAX_MB = 50;
