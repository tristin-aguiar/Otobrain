"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";
import { isISODate } from "@/lib/dates";
import { SIDES, type CalendarKind, type CalendarResource, type RemindChoice } from "@/lib/calendar";

const REMIND: RemindChoice[] = ["15m", "1h", "night", "morning"];

// Every query also filters on user_id; the database's row-level security
// enforces the same rule, so one person can never touch another's calendar.

const KINDS: CalendarKind[] = ["case", "todo", "note", "date"];
const clip = (v: FormDataEntryValue | null, n: number) => String(v ?? "").trim().slice(0, n);

function readItem(formData: FormData) {
  const kind = String(formData.get("kind")) as CalendarKind;
  const day = String(formData.get("day"));
  const title = clip(formData.get("title"), 200);
  if (!KINDS.includes(kind) || !isISODate(day) || !title) throw new Error("Each entry needs a type, a date and a title.");
  const side = String(formData.get("side") || "");
  const t = (k: string) => (/^\d{2}:\d{2}$/.test(String(formData.get(k))) ? String(formData.get(k)) : null);
  const start_time = t("start_time");
  let end_time = start_time ? t("end_time") : null;
  if (start_time && end_time && end_time < start_time) end_time = null;
  return {
    kind,
    day,
    title,
    details: clip(formData.get("details"), 5000),
    side: kind === "case" && SIDES.includes(side) ? side : null,
    attending: kind === "case" ? clip(formData.get("attending"), 10).toUpperCase() || null : null,
    start_time,
    end_time,
    remind: formData.get("remind_on") && REMIND.includes(String(formData.get("remind")) as RemindChoice) ? (String(formData.get("remind")) as RemindChoice) : null,
  };
}

const back = (formData: FormData, fallback: string) => {
  const r = String(formData.get("return") || "");
  return r.startsWith("/calendar") ? r : fallback;
};

export async function addItem(formData: FormData) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  const row = readItem(formData);
  const { data, error } = await supabase.from("calendar_items").insert({ ...row, user_id: user.id }).select("id").single();
  if (error) throw new Error("Couldn't save that entry. Try again.");
  revalidatePath("/calendar", "layout");
  revalidatePath("/");
  redirect(row.kind === "case" && formData.get("open") === "1" ? `/calendar/${data.id}` : back(formData, `/calendar?day=${row.day}`));
}

export async function updateItem(id: number, formData: FormData) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  const row = readItem(formData);
  const { error } = await supabase.from("calendar_items").update(row).eq("id", id).eq("user_id", user.id);
  if (error) throw new Error("Couldn't save your changes. Try again.");
  revalidatePath("/calendar", "layout");
  revalidatePath("/");
  redirect(back(formData, `/calendar/${id}`));
}

export async function deleteItem(id: number, day: string) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  await supabase.from("calendar_items").delete().eq("id", id).eq("user_id", user.id);
  revalidatePath("/calendar", "layout");
  revalidatePath("/");
  redirect(`/calendar?day=${isISODate(day) ? day : ""}`);
}

export async function toggleDone(id: number, done: boolean, returnTo: string) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  await supabase.from("calendar_items").update({ done }).eq("id", id).eq("user_id", user.id);
  revalidatePath("/calendar", "layout");
  revalidatePath("/");
  redirect(returnTo.startsWith("/calendar") || returnTo === "/" ? returnTo : "/calendar");
}

// The user's own links for a case: videos, didactic slides, articles.
export async function addResource(id: number, formData: FormData) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  let url = clip(formData.get("url"), 1000);
  if (url && !/^https?:\/\//i.test(url)) url = "https://" + url;
  try { new URL(url); } catch { redirect(`/calendar/${id}?error=link`); }
  const label = clip(formData.get("label"), 120) || new URL(url).hostname;
  const { data } = await supabase.from("calendar_items").select("resources").eq("id", id).eq("user_id", user.id).single();
  const list = ((data?.resources || []) as CalendarResource[]).concat({ label, url }).slice(0, 30);
  await supabase.from("calendar_items").update({ resources: list }).eq("id", id).eq("user_id", user.id);
  revalidatePath(`/calendar/${id}`);
  redirect(`/calendar/${id}#read-up`);
}

export async function removeResource(id: number, index: number) {
  const { supabase, user } = await getSessionProfile();
  if (!user) redirect("/login");
  const { data } = await supabase.from("calendar_items").select("resources").eq("id", id).eq("user_id", user.id).single();
  const list = ((data?.resources || []) as CalendarResource[]).filter((_, i) => i !== index);
  await supabase.from("calendar_items").update({ resources: list }).eq("id", id).eq("user_id", user.id);
  revalidatePath(`/calendar/${id}`);
  redirect(`/calendar/${id}#read-up`);
}
