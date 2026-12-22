import JournalTabs from "@/components/JournalTabs";
import { requireJournal } from "@/lib/journal";

export default async function JournalLayout({ children }: { children: React.ReactNode }) {
  await requireJournal();
  return (
    <div className="home" style={{ maxWidth: 860, gap: 22 }}>
      <header className="stack" style={{ gap: 8 }}>
        <div className="row"><span className="tag tag-private">Only you can see this</span></div>
        <h1 className="page-title">My Journal</h1>
      </header>
      <JournalTabs />
      {children}
    </div>
  );
}
