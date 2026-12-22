import Link from "next/link";
import { notFound } from "next/navigation";
import PostDraft from "@/components/PostDraft";
import { TARGETS } from "@/lib/bootcamp";
import { startOfWeek } from "@/lib/dates";
import { requireJournal, rows, type Book, type Workout } from "@/lib/journal";
import { bookPost, workoutPost } from "@/lib/journal-text";

export const metadata = { title: "Make a post" };

export default async function PostPage({ searchParams }: { searchParams: Promise<{ book?: string; workout?: string }> }) {
  const [sp, { supabase, userId }] = await Promise.all([searchParams, requireJournal()]);
  const kind = sp.book ? "book" : "workout";
  const id = Number(sp.book || sp.workout);
  if (!Number.isInteger(id) || id < 1) notFound();
  let saved: string, fresh: string;
  if (kind === "book") {
    const b = rows<Book>(await supabase.from("journal_books").select("*").eq("user_id", userId).eq("id", id))[0];
    if (!b) notFound();
    [saved, fresh] = [b.post, bookPost(b)];
  } else {
    const w = rows<Workout>(await supabase.from("journal_workouts").select("*").eq("user_id", userId).eq("id", id))[0];
    if (!w) notFound();
    const week = rows<{ id: number; day: string }>(await supabase.from("journal_workouts").select("id, day").eq("user_id", userId).gte("day", startOfWeek(w.day)).lte("day", w.day));
    [saved, fresh] = [w.post, workoutPost(w, week.filter((x) => x.day < w.day || x.id <= w.id).length, TARGETS.workouts)];
  }
  return (
    <>
      <div className="stack" style={{ gap: 4 }}>
        <Link href={kind === "book" ? "/journal/books" : "/journal/fitness"} className="small">‹ {kind === "book" ? "Books" : "Fitness"}</Link>
        <h2 className="serif" style={{ fontSize: 22 }}>Make a post</h2>
        <p className="small muted" style={{ margin: 0 }}>Started from what you logged. Make it sound like you, then copy it wherever you post.</p>
      </div>
      <PostDraft key={`${kind}${id}`} kind={kind} id={id} saved={saved} fresh={fresh} />
    </>
  );
}
