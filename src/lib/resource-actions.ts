"use server";

import { revalidatePath } from "next/cache";
import { getSessionProfile } from "@/lib/supabase/server";
import { ITEM_TYPES, RESOURCE_KINDS, type ItemType } from "@/lib/resources";

async function admin() {
  const ctx = await getSessionProfile();
  if (!ctx.user || !ctx.isAdmin) throw new Error("Only the site admin can change resources.");
  return ctx;
}

function checkItem(itemType: string) {
  if (!ITEM_TYPES.includes(itemType as ItemType)) throw new Error("Unknown item type.");
}

function clean(v: FormDataEntryValue | null) {
  const s = v == null ? "" : String(v).trim();
  return s || null;
}

function cleanUrl(v: FormDataEntryValue | null) {
  const s = clean(v);
  if (!s) return null;
  const url = /^https?:\/\//i.test(s) ? s : "https://" + s;
  try {
    new URL(url);
    return url;
  } catch {
    return null;
  }
}

// Add a textbook chapter from the curriculum as a resource on this item.
// The chapter box is a type-to-search list whose values look like
// "Cummings ch. 176 — Neoplasms of the Posterior Fossa".
export async function addChapterResource(itemType: ItemType, itemId: number, path: string, formData: FormData) {
  checkItem(itemType);
  const { supabase, user } = await admin();
  const picked = String(formData.get("chapter") || "");
  const m = picked.match(/^(.+?) ch\. (\d+)\b/);
  if (!m) return;
  const { data: book } = await supabase.from("textbooks").select("id, short_name, edition").eq("short_name", m[1]).maybeSingle();
  if (!book) return;
  const { data: ch } = await supabase.from("chapters").select("id, number, title").eq("textbook_id", book.id).eq("number", Number(m[2])).maybeSingle();
  if (!ch) return;

  // Reuse the resource if this chapter is already in the library.
  let { data: res } = await supabase.from("resources").select("id").eq("kind", "textbook").eq("chapter_id", ch.id).maybeSingle();
  if (!res) {
    const ins = await supabase
      .from("resources")
      .insert({ kind: "textbook", title: ch.title, chapter_id: ch.id, source: book.short_name, description: clean(formData.get("description")), created_by: user!.id })
      .select("id")
      .single();
    res = ins.data;
  }
  if (res) await supabase.from("resource_links").upsert({ resource_id: res.id, item_type: itemType, item_id: itemId });
  revalidatePath(path);
}

// Add a new podcast, didactic, lecture, slide deck, article, video or other link.
export async function addResource(itemType: ItemType, itemId: number, path: string, formData: FormData) {
  checkItem(itemType);
  const { supabase, user } = await admin();
  const kind = String(formData.get("kind") || "");
  const title = clean(formData.get("title"));
  if (!RESOURCE_KINDS.some((k) => k.key === kind) || !title) return;
  const { data: res } = await supabase
    .from("resources")
    .insert({
      kind,
      title,
      url: cleanUrl(formData.get("url")),
      source: clean(formData.get("source")),
      description: clean(formData.get("description")),
      created_by: user!.id,
    })
    .select("id")
    .single();
  if (res) await supabase.from("resource_links").insert({ resource_id: res.id, item_type: itemType, item_id: itemId });
  revalidatePath(path);
}

// Attach a resource that already exists (added on another page).
export async function attachResource(itemType: ItemType, itemId: number, path: string, formData: FormData) {
  checkItem(itemType);
  const { supabase } = await admin();
  const id = Number(formData.get("resource_id"));
  if (!id) return;
  await supabase.from("resource_links").upsert({ resource_id: id, item_type: itemType, item_id: itemId });
  revalidatePath(path);
}

// Remove a resource from this page only. It stays on any other page that uses it.
export async function detachResource(resourceId: number, itemType: ItemType, itemId: number, path: string) {
  checkItem(itemType);
  const { supabase } = await admin();
  await supabase.from("resource_links").delete().eq("resource_id", resourceId).eq("item_type", itemType).eq("item_id", itemId);
  // A resource used nowhere is removed from the library.
  const { count } = await supabase.from("resource_links").select("resource_id", { count: "exact", head: true }).eq("resource_id", resourceId);
  if (count === 0) await supabase.from("resources").delete().eq("id", resourceId);
  revalidatePath(path);
}

// Link this item to another library item. Shows on both pages.
export async function addRelated(itemType: ItemType, itemId: number, path: string, formData: FormData) {
  checkItem(itemType);
  const { supabase } = await admin();
  const [toType, toIdRaw] = String(formData.get("target") || "").split(":");
  const toId = Number(toIdRaw);
  if (!ITEM_TYPES.includes(toType as ItemType) || !toId || (toType === itemType && toId === itemId)) return;
  const { data: existing } = await supabase
    .from("library_links")
    .select("id")
    .or(`and(from_type.eq.${itemType},from_id.eq.${itemId},to_type.eq.${toType},to_id.eq.${toId}),and(from_type.eq.${toType},from_id.eq.${toId},to_type.eq.${itemType},to_id.eq.${itemId})`)
    .limit(1);
  if (!existing?.length) {
    await supabase.from("library_links").insert({ from_type: itemType, from_id: itemId, to_type: toType, to_id: toId });
  }
  revalidatePath(path);
}

export async function removeRelated(linkId: number, path: string) {
  const { supabase } = await admin();
  await supabase.from("library_links").delete().eq("id", linkId);
  revalidatePath(path);
}
