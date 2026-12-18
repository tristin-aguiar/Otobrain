import FlashcardFace from "@/components/FlashcardFace";
import { cardOrds, type Flashcard } from "@/lib/flashcards";
import { deleteCard, saveCard, setCardPublished } from "@/lib/study-actions";

// Cards for one entry (or the admin draft queue). Admins can publish, edit and
// delete each card; everyone else sees published cards only (enforced by RLS).
export default function CardList({ cards, isAdmin, path }: { cards: Flashcard[]; isAdmin: boolean; path: string }) {
  if (!cards.length) return <p className="small muted" style={{ margin: 0 }}>No cards yet.</p>;
  return (
    <div>
      {cards.map((c) => {
        const publish = setCardPublished.bind(null, c.id, !c.published, path);
        const save = saveCard.bind(null, c.id, path);
        const remove = deleteCard.bind(null, c.id, path);
        return (
          <div key={c.id} className="card-list-item">
            <div className="stack" style={{ gap: 8, minWidth: 0 }}>
              <div className="row small" style={{ gap: 6 }}>
                <span className="tag tag-plain">{c.kind === "occlusion" ? "Image occlusion" : c.kind === "cloze" ? `Cloze${cardOrds(c).length > 1 ? ` · ${cardOrds(c).length} cards` : ""}` : "Basic"}</span>
                {!c.published && <span className="tag tag-draft">Draft</span>}
              </div>
              <FlashcardFace card={c} ord={cardOrds(c)[0]} reveal={true} />
              {isAdmin && c.kind !== "occlusion" && (
                <details>
                  <summary className="small" style={{ cursor: "pointer" }}>Edit</summary>
                  <form action={save} className="stack" style={{ gap: 8, marginTop: 8 }}>
                    <label className="field">{c.kind === "cloze" ? "Text (wrap answers in {{c1::…}})" : "Front"}<textarea name="front" rows={3} defaultValue={c.front} /></label>
                    {c.kind === "basic" && <label className="field">Back<textarea name="back" rows={2} defaultValue={c.back} /></label>}
                    <label className="field">Extra (shown with the answer)<textarea name="extra" rows={2} defaultValue={c.extra} /></label>
                    <div className="row"><button className="btn btn-sm" type="submit">Save card</button></div>
                  </form>
                  <form action={remove} className="row" style={{ marginTop: 8 }}>
                    <label className="check small"><input type="checkbox" required /> Delete this card</label>
                    <button className="btn btn-danger btn-sm" type="submit">Delete</button>
                  </form>
                </details>
              )}
            </div>
            {isAdmin && (
              <form action={publish}>
                <button className={"btn btn-sm" + (c.published ? "" : " btn-primary")} type="submit">{c.published ? "Unpublish" : "Publish"}</button>
              </form>
            )}
          </div>
        );
      })}
    </div>
  );
}
