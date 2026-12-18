"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";
import { isISODate } from "@/lib/dates";
import type { EventKind } from "@/lib/program-events";

// Admin-only. The database's row-level security enforces the same rule.

const KINDS: EventKind[] = ["didactics", "grand_rounds", "journal_club", "course", "event"];
const clip = (v: FormDataEntryValue | null, n: number) => String(v ?? "").trim().slice(0, n);
const time = (v: FormDataEntryValue | null) => (/^\d{2}:\d{2}$/.test(String(v)) ? String(v) : null);

async function admin() {
  const s = await getSessionProfile();
  if (!s.user) redirect("/login");
  if (!s.isAdmin) throw new Error("Only an admin can change program events.");
  return s;
}

function readEvent(formData: FormData, program: string | null) {
  const kind = String(formData.get("kind")) as EventKind;
  const day = String(formData.get("day"));
  const title = clip(formData.get("title"), 200);
  if (!KINDS.includes(kind) || !isISODate(day) || !title) throw new Error("Each event needs a type, a date and a title.");
  return {
    kind,
    day,
    title,
    start_time: time(formData.get("start_time")),
    end_time: time(formData.get("end_time")),
    location: clip(formData.get("location"), 200) || null,
    details: clip(formData.get("details"), 5000),
    program: formData.get("audience") === "everyone" ? null : program,
  };
}

const refresh = (id?: number) => {
  revalidatePath("/calendar", "layout");
  revalidatePath("/");
  if (id) revalidatePath(`/calendar/event/${id}`);
};

export async function addEvent(formData: FormData) {
  const { supabase, profile } = await admin();
  const row = readEvent(formData, profile?.program ?? null);
  const { data, error } = await supabase.from("program_events").insert(row).select("id").single();
  if (error) throw new Error("Couldn't save that event. Try again.");
  refresh();
  redirect(`/calendar/event/${data.id}`);
}

export async function updateEvent(id: number, formData: FormData) {
  const { supabase, profile } = await admin();
  const row = readEvent(formData, profile?.program ?? null);
  const { error } = await supabase.from("program_events").update(row).eq("id", id);
  if (error) throw new Error("Couldn't save your changes. Try again.");
  refresh(id);
  redirect(`/calendar/event/${id}`);
}

export async function deleteEvent(id: number, day: string) {
  const { supabase } = await admin();
  const { data: files } = await supabase.from("program_event_materials").select("file_path").eq("event_id", id).not("file_path", "is", null);
  const paths = (files || []).map((f: { file_path: string }) => f.file_path);
  if (paths.length) await supabase.storage.from("program-materials").remove(paths);
  await supabase.from("program_events").delete().eq("id", id);
  refresh();
  redirect(`/calendar?day=${isISODate(day) ? day : ""}`);
}

// Called by the upload box once the file is in storage.
export async function recordFile(eventId: number, path: string, fileName: string, title: string) {
  const { supabase } = await admin();
  if (!path.startsWith(`${eventId}/`)) throw new Error("Upload went to the wrong folder.");
  const { error } = await supabase.from("program_event_materials").insert({
    event_id: eventId, kind: "file", file_path: path, file_name: fileName.slice(0, 300),
    title: (title.trim() || fileName).slice(0, 300),
  });
  if (error) {
    await supabase.storage.from("program-materials").remove([path]);
    throw new Error("Couldn't attach that file. Try again.");
  }
  refresh(eventId);
}

export async function addLink(eventId: number, formData: FormData) {
  const { supabase } = await admin();
  const kind = formData.get("kind") === "article" ? "article" : "link";
  let url = clip(formData.get("url"), 1000);
  if (url && !/^https?:\/\//i.test(url)) url = "https://" + url;
  if (url) { try { new URL(url); } catch { redirect(`/calendar/event/${eventId}?error=link#materials`); } }
  if (kind === "link" && !url) redirect(`/calendar/event/${eventId}?error=link#materials`);
  const title = clip(formData.get("title"), 300) || (url ? new URL(url).hostname : "");
  if (!title) redirect(`/calendar/event/${eventId}?error=title#materials`);
  await supabase.from("program_event_materials").insert({
    event_id: eventId, kind, title, url: url || null, citation: clip(formData.get("citation"), 500) || null,
  });
  refresh(eventId);
  redirect(`/calendar/event/${eventId}#materials`);
}

export async function removeMaterial(eventId: number, materialId: number) {
  const { supabase } = await admin();
  const { data } = await supabase.from("program_event_materials").select("file_path").eq("id", materialId).eq("event_id", eventId).maybeSingle();
  if (data?.file_path) await supabase.storage.from("program-materials").remove([data.file_path]);
  await supabase.from("program_event_materials").delete().eq("id", materialId).eq("event_id", eventId);
  refresh(eventId);
  redirect(`/calendar/event/${eventId}#materials`);
}
