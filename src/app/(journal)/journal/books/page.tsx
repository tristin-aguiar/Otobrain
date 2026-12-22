import Link from "next/link";
import { DeleteForm, Meter } from "@/components/journal";
import { GOALS, TARGETS } from "@/lib/bootcamp";
import { fmt, startOfWeek, todayISO } from "@/lib/dates";
import { BOOK_STATUS, requireJournal, rows, type Book, type BookStatus, type Reading } from "@/lib/journal";
import { addBook, addReading, deleteBook, deleteReading, updateBook } from "@/lib/journal-actions";

export const metadata = { title: "Book log" };

function BookFields({ book, today }: { book?: Book; today: string }) {
  return (
    <>
      <div className="cal-form-row">
        <label className="field" style={{ flex: "2 1 200px" }}>Title<input name="title" defaultValue={book?.title} maxLength={200} required /></label>
        <label className="field" style={{ flex: "1 1 160px" }}>Author<input name="author" defaultValue={book?.author} maxLength={200} /></label>
        <label className="field" style={{ flex: "1 1 130px" }}>Status<select name="status" defaultValue={book?.status ?? "reading"}>{Object.entries(BOOK_STATUS).map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select></label>
      </div>
      {book && (
        <>
          <div className="cal-form-row">
            <label className="field" style={{ flex: "1 1 130px" }}>Score<select name="rating" defaultValue={book.rating ?? ""}><option value="">Not scored</option>{[1, 2, 3, 4, 5].map((n) => <option key={n} value={n}>{n} of 5</option>)}</select></label>
            <label className="field" style={{ flex: "1 1 130px" }}>Finished on<input name="finished_on" type="date" defaultValue={book.finished_on ?? today} max={today} /></label>
          </div>
          <label className="field">The idea I&apos;m keeping<input name="takeaway" defaultValue={book.takeaway} maxLength={1000} /></label>
          <label className="field">My review<textarea name="review" rows={5} defaultValue={book.review} maxLength={20000} placeholder="The book in two sentences, and who should read it" /></label>
        </>
      )}
      <label className="check"><input type="checkbox" name="medical" defaultChecked={book?.medical} /> This is a medical book</label>
    </>
  );
}

export default async function BooksPage() {
  const { supabase, userId } = await requireJournal();
  const today = todayISO();
  const [bRes, rRes] = await Promise.all([
    supabase.from("journal_books").select("*").eq("user_id", userId).order("finished_on", { ascending: false, nullsFirst: true }).order("id", { ascending: false }),
    supabase.from("journal_reading").select("*").eq("user_id", userId).gte("day", startOfWeek(today)).order("day", { ascending: false }).order("id", { ascending: false }),
  ]);
  const books = rows<Book>(bRes);
  const reading = rows<Reading>(rRes);
  const finished = books.filter((b) => b.status === "finished");
  const now = books.filter((b) => b.status === "reading");
  const title = (id: number | null) => books.find((b) => b.id === id)?.title;

  return (
    <>
      <div className="stat-grid">
        <Meter label="Books finished" value={finished.length} target={GOALS.books} />
        <Meter label="Not about medicine" value={finished.filter((b) => !b.medical).length} target={GOALS.nonMedical} />
        <Meter label="Reading this week" value={reading.reduce((a, r) => a + r.minutes, 0)} target={TARGETS.reading} unit="min" />
      </div>

      <section className="card">
        <h2>Log reading time</h2>
        <form action={addReading} className="cal-form-row">
          <label className="field" style={{ flex: "1 1 90px" }}>Minutes<input name="minutes" type="number" min={1} max={1440} inputMode="numeric" defaultValue={20} required /></label>
          <label className="field" style={{ flex: "2 1 180px" }}>Book<select key={now[0]?.id} name="book_id" defaultValue={now[0]?.id ?? ""}><option value="">No book picked</option>{books.filter((b) => b.status !== "want").map((b) => <option key={b.id} value={b.id}>{b.title}</option>)}</select></label>
          <label className="field" style={{ flex: "1 1 130px" }}>Day<input name="day" type="date" defaultValue={today} max={today} required /></label>
          <button className="btn btn-primary" type="submit" style={{ alignSelf: "flex-end" }}>Save</button>
        </form>
        {reading.length > 0 && (
          <details>
            <summary className="res-summary small">This week&apos;s reading ({reading.length})</summary>
            <ul className="cal-items">
              {reading.map((r) => (
                <li key={r.id} className="cal-item">
                  <span className="cal-item-title">{fmt(r.day, { weekday: "short", month: "short", day: "numeric" })} · {r.minutes} min{title(r.book_id) ? ` · ${title(r.book_id)}` : ""}</span>
                  <form action={deleteReading.bind(null, r.id)}><button className="btn btn-sm" type="submit" aria-label={`Remove ${r.minutes} minutes on ${r.day}`}>Remove</button></form>
                </li>
              ))}
            </ul>
          </details>
        )}
      </section>

      <section className="card">
        <h2>Add a book</h2>
        <form action={addBook} className="stack">
          <BookFields today={today} />
          <div><button className="btn" type="submit">Add book</button></div>
        </form>
      </section>

      {books.length === 0 && <div className="empty">No books yet. Add the one on your nightstand.</div>}
      {(["reading", "finished", "want", "stopped"] as BookStatus[]).map((s) => {
        const list = books.filter((b) => b.status === s);
        if (!list.length) return null;
        return (
          <section key={s} className="stack">
            <h2 className="group-title" style={{ margin: 0 }}>{BOOK_STATUS[s]}</h2>
            {list.map((b) => (
              <article key={b.id} className="card">
                <div className="between" style={{ alignItems: "baseline", gap: 8 }}>
                  <h3 className="serif" style={{ fontSize: 18 }}>{b.title}</h3>
                  {b.rating && <span className="small" aria-label={`${b.rating} of 5`}>{"★".repeat(b.rating)}{"☆".repeat(5 - b.rating)}</span>}
                </div>
                <span className="small muted">{[b.author, b.finished_on && `finished ${fmt(b.finished_on, { month: "long", day: "numeric" })}`, b.medical && "medical"].filter(Boolean).join(" · ")}</span>
                {b.takeaway && <p style={{ margin: 0, fontWeight: 500 }}>{b.takeaway}</p>}
                {b.review && <p style={{ margin: 0, whiteSpace: "pre-line", fontSize: 15 }}>{b.review}</p>}
                {b.status !== "want" && (b.review || b.post) && <Link className="btn btn-sm" style={{ alignSelf: "flex-start" }} href={`/journal/post?book=${b.id}`}>{b.post ? "Open my post draft" : "Turn into a post"}</Link>}
                <details>
                  <summary className="res-summary small">{b.review ? "Edit" : "Update or review"}</summary>
                  <form key={JSON.stringify(b)} action={updateBook.bind(null, b.id)} className="stack" style={{ margin: "8px 0 12px" }}>
                    <BookFields book={b} today={today} />
                    <div><button className="btn" type="submit">Save</button></div>
                  </form>
                  <DeleteForm action={deleteBook.bind(null, b.id)} what="book and its review" />
                </details>
              </article>
            ))}
          </section>
        );
      })}
    </>
  );
}
