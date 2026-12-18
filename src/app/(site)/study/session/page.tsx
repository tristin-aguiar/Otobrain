import Link from "next/link";
import StudySession from "@/components/StudySession";
import { getSessionProfile } from "@/lib/supabase/server";

export const metadata = { title: "Study session" };

export default async function SessionPage({ searchParams }: { searchParams: Promise<{ deck?: string; label?: string; drafts?: string }> }) {
  const { deck = "all", label = "Everything", drafts } = await searchParams;
  const { isAdmin } = await getSessionProfile();
  return (
    <>
      <Link href="/study" className="small">← Study</Link>
      <StudySession deck={deck} deckLabel={label} drafts={isAdmin && drafts === "1"} />
    </>
  );
}
