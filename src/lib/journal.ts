import { notFound, redirect } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";

export type Entry = { id: number; day: string; prompt: string | null; body: string; transcript: string; audio_path: string | null; audio_seconds: number | null; created_at: string };
export type WeekLog = { week: string; study_hours: number | null; energy: number | null; gave: string; drained: string; change_next: string };
export type Workout = { id: number; day: string; kind: "strength" | "cardio" | "other"; title: string; minutes: number; miles: number | null; effort: number | null; notes: string; post: string };
export type FitnessTest = { week: string; mile_seconds: number | null; pushups: number | null; plank_seconds: number | null; hang_seconds: number | null };
export type Book = { id: number; title: string; author: string; status: BookStatus; medical: boolean; finished_on: string | null; rating: number | null; takeaway: string; review: string; post: string };
export type JournalSettings = { remind: boolean; remind_at: string };
export type BookStatus = "want" | "reading" | "finished" | "stopped";
export type Reading = { id: number; day: string; minutes: number; book_id: number | null };

export const BOOK_STATUS: Record<BookStatus, string> = { reading: "Reading now", want: "Want to read", finished: "Finished", stopped: "Stopped" };
export const WORKOUT_KIND: Record<Workout["kind"], string> = { strength: "Strength", cardio: "Cardio", other: "Other" };
export const AUDIO_BUCKET = "journal-audio";

export const clock = (s: number | null | undefined) => (s == null ? "" : `${Math.floor(s / 60)}:${String(Math.round(s) % 60).padStart(2, "0")}`);

// The journal exists only for admins. The database enforces the same rule and
// also limits every row to the person who wrote it.
export async function requireJournal() {
  const s = await getSessionProfile();
  if (!s.user) redirect("/login");
  if (!s.isAdmin) notFound();
  return { supabase: s.supabase, userId: s.user.id };
}

// A failed read must not look like an empty journal.
export function rows<T>(res: { data: unknown; error: unknown }): T[] {
  if (res.error) throw new Error("Couldn't load your journal. Nothing was lost; reload to try again.");
  return (res.data || []) as T[];
}
