"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { isISODate, startOfWeek, todayISO } from "@/lib/dates";
import { CHECK_KEYS, TEST_WEEKS } from "@/lib/bootcamp";
import { AUDIO_BUCKET, BOOK_STATUS, WORKOUT_KIND, requireJournal, type BookStatus, type Workout } from "@/lib/journal";

const clip = (v: FormDataEntryValue | null, n: number) => String(v ?? "").trim().slice(0, n);
const num = (v: FormDataEntryValue | null, min: number, max: number) => {
  const s = String(v ?? "").trim();
  const n = Number(s);
  return s && Number.isFinite(n) && n >= min && n <= max ? n : null;
};
const int = (v: FormDataEntryValue | null, min: number, max: number) => {
  const n = num(v, min, max);
  return n == null ? null : Math.round(n);
};
const dayOf = (v: FormDataEntryValue | null) => (isISODate(String(v)) ? String(v) : todayISO());
// "7:45" or plain seconds.
const seconds = (v: FormDataEntryValue | null) => {
  const m = /^(\d{1,3}):([0-5]\d)$/.exec(String(v ?? "").trim());
  return m ? Number(m[1]) * 60 + Number(m[2]) : int(v, 1, 7200);
};
const back = (v: FormDataEntryValue | string | null, fallback: string) => (/^\/journal(\/|\?|#|$)/.test(String(v ?? "")) ? String(v) : fallback);
const ok = (error: unknown) => {
  if (error) throw new Error("Couldn't save that. Try again.");
  revalidatePath("/journal", "layout");
};

// ---------- Reflections ----------

export type ReflectionInput = { day: string; body: string; transcript: string; prompt: string; audioPath: string | null; audioSeconds: number | null };

// Returns an error instead of throwing, so the page keeps what was typed or recorded.
export async function saveReflection(input: ReflectionInput): Promise<{ error?: string }> {
  const { supabase, userId } = await requireJournal();
  const body = String(input.body || "").trim();
  const audio_path = input.audioPath && String(input.audioPath).startsWith(userId + "/") ? String(input.audioPath) : null;
  if (!body && !audio_path) return { error: "Type something or record a reflection first." };
  if (body.length > 20000) return { error: "That reflection is over 20,000 characters. Split it in two." };
  const { error } = await supabase.from("journal_entries").insert({
    user_id: userId,
    day: isISODate(input.day) ? input.day : todayISO(),
    prompt: String(input.prompt || "").slice(0, 300) || null,
    body,
    transcript: audio_path ? String(input.transcript || "").trim().slice(0, 40000) : "",
    audio_path,
    audio_seconds: audio_path && Number.isFinite(input.audioSeconds) ? Math.min(36000, Math.max(0, Math.round(input.audioSeconds!))) : null,
  });
  if (error) return { error: "Couldn't save your reflection. It's still here, so try again." };
  revalidatePath("/journal", "layout");
  return {};
}

export async function updateReflection(id: number, formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_entries").update({
    body: clip(formData.get("body"), 20000),
    day: dayOf(formData.get("day")),
    ...(formData.has("transcript") ? { transcript: clip(formData.get("transcript"), 40000) } : {}),
  }).eq("id", id).eq("user_id", userId);
  ok(error);
  redirect(`/journal/reflections#e${id}`);
}

export async function saveTranscript(id: number, text: string): Promise<{ error?: string }> {
  const { supabase, userId } = await requireJournal();
  const { data, error } = await supabase.from("journal_entries").update({ transcript: String(text).trim().slice(0, 40000) }).eq("id", id).eq("user_id", userId).not("audio_path", "is", null).select("id");
  if (error || !data?.length) return { error: "Couldn't save the text. Try again." };
  revalidatePath("/journal", "layout");
  return {};
}

export async function deleteReflection(id: number) {
  const { supabase, userId } = await requireJournal();
  const { data } = await supabase.from("journal_entries").select("audio_path").eq("id", id).eq("user_id", userId).maybeSingle();
  // The recording goes first: if that fails, the entry stays and can be deleted again.
  if (data?.audio_path) {
    const { error } = await supabase.storage.from(AUDIO_BUCKET).remove([data.audio_path]);
    if (error) throw new Error("Couldn't delete the recording. Try again.");
  }
  const { error } = await supabase.from("journal_entries").delete().eq("id", id).eq("user_id", userId);
  ok(error);
  redirect("/journal/reflections");
}

// ---------- Evening reminder ----------

export async function saveReminder(formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const at = String(formData.get("remind_at") || "");
  if (!/^\d{2}:\d{2}$/.test(at) || at < "12:00" || at > "22:30") throw new Error("Pick a time between noon and 10:30 PM.");
  const { error } = await supabase.from("journal_settings").upsert({ user_id: userId, remind: formData.get("remind") === "on", remind_at: at });
  ok(error);
  redirect("/journal?reminder=saved#reminder");
}

// ---------- Posts ----------

export async function savePost(kind: "book" | "workout", id: number, text: string): Promise<{ error?: string }> {
  const { supabase, userId } = await requireJournal();
  const { data, error } = await supabase.from(kind === "book" ? "journal_books" : "journal_workouts").update({ post: String(text).slice(0, 10000) }).eq("id", id).eq("user_id", userId).select("id");
  if (error || !data?.length) return { error: "Couldn't save the draft. Your words are still here, so try again." };
  revalidatePath("/journal", "layout");
  return {};
}

// ---------- Plan and weekly check-in ----------

export async function toggleCheck(key: string, on: boolean) {
  const { supabase, userId } = await requireJournal();
  if (!CHECK_KEYS.has(key)) throw new Error("Unknown item.");
  const { error } = on
    ? await supabase.from("journal_checks").upsert({ user_id: userId, key, done_on: todayISO() })
    : await supabase.from("journal_checks").delete().eq("user_id", userId).eq("key", key);
  ok(error);
}

export async function saveWeek(week: string, formData: FormData) {
  const { supabase, userId } = await requireJournal();
  if (!isISODate(week) || startOfWeek(week) !== week) throw new Error("Unknown week.");
  const { error } = await supabase.from("journal_weeks").upsert({
    user_id: userId,
    week,
    study_hours: num(formData.get("study_hours"), 0, 168),
    energy: int(formData.get("energy"), 1, 5),
    gave: clip(formData.get("gave"), 5000),
    drained: clip(formData.get("drained"), 5000),
    change_next: clip(formData.get("change_next"), 5000),
  });
  ok(error);
  redirect(`/journal?week=${week}&saved=1#check-in`);
}

// ---------- Fitness ----------

export async function addWorkout(formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const kind = String(formData.get("kind")) as Workout["kind"];
  const minutes = int(formData.get("minutes"), 1, 1440);
  if (!(kind in WORKOUT_KIND) || !minutes) throw new Error("A workout needs a type and its minutes.");
  const { error } = await supabase.from("journal_workouts").insert({
    user_id: userId,
    day: dayOf(formData.get("day")),
    kind,
    title: clip(formData.get("title"), 120) || WORKOUT_KIND[kind],
    minutes,
    miles: num(formData.get("miles"), 0, 500),
    effort: int(formData.get("effort"), 1, 5),
    notes: clip(formData.get("notes"), 5000),
  });
  ok(error);
  redirect("/journal/fitness");
}

export async function deleteWorkout(id: number) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_workouts").delete().eq("id", id).eq("user_id", userId);
  ok(error);
  redirect("/journal/fitness");
}

export async function saveFitnessTest(week: string, formData: FormData) {
  const { supabase, userId } = await requireJournal();
  if (!TEST_WEEKS.includes(week)) throw new Error("Unknown test week.");
  const { error } = await supabase.from("journal_fitness_tests").upsert({
    user_id: userId,
    week,
    mile_seconds: seconds(formData.get("mile")),
    pushups: int(formData.get("pushups"), 0, 1000),
    plank_seconds: seconds(formData.get("plank")),
    hang_seconds: seconds(formData.get("hang")),
  });
  ok(error);
  redirect("/journal/fitness#test");
}

// ---------- Books ----------

function readBook(formData: FormData) {
  const title = clip(formData.get("title"), 200);
  const status = String(formData.get("status")) as BookStatus;
  if (!title || !(status in BOOK_STATUS)) throw new Error("A book needs a title.");
  return {
    title,
    author: clip(formData.get("author"), 200),
    status,
    medical: formData.get("medical") === "on",
    finished_on: status === "finished" ? dayOf(formData.get("finished_on")) : null,
    rating: int(formData.get("rating"), 1, 5),
    takeaway: clip(formData.get("takeaway"), 1000),
    review: clip(formData.get("review"), 20000),
  };
}

export async function addBook(formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_books").insert({ ...readBook(formData), user_id: userId });
  ok(error);
  redirect("/journal/books");
}

export async function updateBook(id: number, formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_books").update(readBook(formData)).eq("id", id).eq("user_id", userId);
  ok(error);
  redirect("/journal/books");
}

export async function deleteBook(id: number) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_books").delete().eq("id", id).eq("user_id", userId);
  ok(error);
  redirect("/journal/books");
}

export async function addReading(formData: FormData) {
  const { supabase, userId } = await requireJournal();
  const minutes = int(formData.get("minutes"), 1, 1440);
  if (!minutes) throw new Error("Enter the minutes you read.");
  const { error } = await supabase.from("journal_reading").insert({ user_id: userId, day: dayOf(formData.get("day")), minutes, book_id: int(formData.get("book_id"), 1, 1e12) });
  ok(error);
  redirect(back(formData.get("return"), "/journal/books"));
}

export async function deleteReading(id: number) {
  const { supabase, userId } = await requireJournal();
  const { error } = await supabase.from("journal_reading").delete().eq("id", id).eq("user_id", userId);
  ok(error);
  redirect("/journal/books");
}

