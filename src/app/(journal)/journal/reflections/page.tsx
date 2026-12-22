import Link from "next/link";
import ReflectionComposer from "@/components/ReflectionComposer";
import { audioLinks, EntryCard } from "@/components/journal";
import { todayISO } from "@/lib/dates";
import { requireJournal, rows, type Entry } from "@/lib/journal";

export const metadata = { title: "Reflections" };
const PAGE = 20;

export default async function ReflectionsPage({ searchParams }: { searchParams: Promise<{ page?: string }> }) {
  const [sp, { supabase, userId }] = await Promise.all([searchParams, requireJournal()]);
  const page = Math.max(1, Math.floor(Number(sp.page)) || 1);
  const found = rows<Entry>(await supabase.from("journal_entries").select("*").eq("user_id", userId)
    .order("day", { ascending: false }).order("id", { ascending: false }).range((page - 1) * PAGE, page * PAGE));
  const entries = found.slice(0, PAGE);
  const audio = await audioLinks(supabase, entries);
  return (
    <>
      {page === 1 && <ReflectionComposer userId={userId} today={todayISO()} />}
      {entries.length === 0 && <div className="empty">Your reflections will show up here, newest first.</div>}
      {entries.map((e) => <EntryCard key={e.id} entry={e} audio={e.audio_path ? audio[e.audio_path] : undefined} editable />)}
      <div className="row">
        {page > 1 && <Link className="btn btn-sm" href={`/journal/reflections?page=${page - 1}`}>‹ Newer</Link>}
        {found.length > PAGE && <Link className="btn btn-sm" href={`/journal/reflections?page=${page + 1}`}>Older ›</Link>}
      </div>
    </>
  );
}
