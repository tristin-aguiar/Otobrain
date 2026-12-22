"use server";

import { randomBytes } from "crypto";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { getSessionProfile } from "@/lib/supabase/server";

// Reminder and calendar-link settings. Row-level security limits every query
// to the signed-in user's own rows.

async function me() {
  const s = await getSessionProfile();
  if (!s.user) redirect("/login");
  return s as typeof s & { user: NonNullable<typeof s.user> };
}

async function upsert(values: Record<string, unknown>) {
  const { supabase, user } = await me();
  const { error } = await supabase.from("calendar_settings").upsert({ user_id: user.id, ...values }, { onConflict: "user_id" });
  if (error) throw new Error("Couldn't save that setting. Try again.");
  revalidatePath("/calendar/settings");
}

export async function setEmailReminders(on: boolean) {
  await upsert({ email_reminders: on });
}

export async function setPushReminders(on: boolean) {
  await upsert({ push_reminders: on });
}

// A new link replaces the old one, so a shared or leaked link stops working.
export async function newFeedLink() {
  await upsert({ feed_token: randomBytes(24).toString("base64url") });
}

export async function removeFeedLink() {
  await upsert({ feed_token: null });
}

type Sub = { endpoint: string; keys: { p256dh: string; auth: string } };

export async function savePushSubscription(sub: Sub, userAgent: string) {
  const { supabase, user } = await me();
  if (!/^https:\/\//.test(sub?.endpoint) || !sub.keys?.p256dh || !sub.keys?.auth) throw new Error("That notification sign-up looks incomplete.");
  await supabase.from("push_subscriptions").delete().eq("endpoint", sub.endpoint).eq("user_id", user.id);
  const { error } = await supabase.from("push_subscriptions").insert({
    user_id: user.id, endpoint: sub.endpoint, p256dh: sub.keys.p256dh, auth: sub.keys.auth, user_agent: userAgent.slice(0, 300),
  });
  if (error) throw new Error("Couldn't turn on notifications. Try again.");
  await upsert({ push_reminders: true });
}

export async function deletePushSubscription(endpoint: string) {
  const { supabase, user } = await me();
  await supabase.from("push_subscriptions").delete().eq("endpoint", endpoint).eq("user_id", user.id);
  revalidatePath("/calendar/settings");
}
