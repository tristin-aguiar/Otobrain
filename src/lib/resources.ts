// Shared lists for the Resources tab and the cross-links between library items.

export type ItemType = "pathology" | "consult_guide" | "radiology" | "basic_science";
export const ITEM_TYPES: ItemType[] = ["pathology", "consult_guide", "radiology", "basic_science"];

// Where each kind of library item lives, and how to name and link it.
export const ITEM_META: Record<ItemType, { table: string; titleField: string; base: string; label: string }> = {
  pathology: { table: "pathology_entries", titleField: "name", base: "/pathology", label: "Pathology" },
  consult_guide: { table: "consult_guides", titleField: "title", base: "/consult-guides", label: "Consult guide" },
  radiology: { table: "radiology_studies", titleField: "name", base: "/radiology", label: "Radiology" },
  basic_science: { table: "basic_science_topics", titleField: "name", base: "/basic-science", label: "Basic science" },
};

// Resource kinds, in the order they appear on the page.
export const RESOURCE_KINDS = [
  { key: "textbook", label: "Textbook", plural: "Textbook chapters", tag: "sp-rhino" },
  { key: "podcast", label: "Podcast", plural: "Podcasts", tag: "sp-laryn" },
  { key: "didactic", label: "Didactic", plural: "Didactics", tag: "sp-oto" },
  { key: "guest_lecture", label: "Guest lecture", plural: "Guest lectures", tag: "sp-fps" },
  { key: "resident_slides", label: "Resident slides", plural: "Resident-led slide decks", tag: "sp-peds" },
  { key: "article", label: "Article", plural: "Articles and guidelines", tag: "sp-sleep" },
  { key: "video", label: "Video", plural: "Videos", tag: "sp-hn" },
  { key: "other", label: "Other", plural: "Other", tag: "sp-gen" },
] as const;

export type ItemRef = { type: ItemType; id: number };
export type ResolvedItem = ItemRef & { title: string; href: string; label: string; published: boolean };

export const refKey = (r: ItemRef) => `${r.type}:${r.id}`;

// Look up titles and links for a set of library items. Items the reader is
// not allowed to see (unpublished, for non-admins) are simply left out.
export async function resolveItems(supabase: any, refs: ItemRef[]): Promise<Map<string, ResolvedItem>> {
  const out = new Map<string, ResolvedItem>();
  await Promise.all(
    ITEM_TYPES.map(async (type) => {
      const ids = [...new Set(refs.filter((r) => r.type === type).map((r) => r.id))];
      if (!ids.length) return;
      const m = ITEM_META[type];
      const { data } = await supabase.from(m.table).select(`id, slug, ${m.titleField}, published`).in("id", ids);
      for (const row of data || []) {
        out.set(`${type}:${row.id}`, { type, id: row.id, title: row[m.titleField], href: `${m.base}/${row.slug}`, label: m.label, published: row.published });
      }
    })
  );
  return out;
}
