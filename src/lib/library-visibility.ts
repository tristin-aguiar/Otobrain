import type { SupabaseClient } from "@supabase/supabase-js";

// Library sections with nothing published yet are hidden from residents,
// so the site doesn't show empty shelves. Admins always see everything.
const SECTION_TABLES: Record<string, string> = {
  pathology: "pathology_entries",
  radiology: "radiology_studies",
  "basic-science": "basic_science_topics",
};

export async function hiddenLibrarySections(supabase: SupabaseClient, isAdmin: boolean): Promise<string[]> {
  if (isAdmin) return [];
  const counts = await Promise.all(
    Object.entries(SECTION_TABLES).map(async ([key, table]) => {
      const { count } = await supabase.from(table).select("id", { count: "exact", head: true });
      return [key, count ?? 0] as const;
    })
  );
  return counts.filter(([, n]) => n === 0).map(([key]) => key);
}
