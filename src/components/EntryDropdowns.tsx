import FlashcardFace from "@/components/FlashcardFace";
import AnkiExport from "@/components/AnkiExport";
import OpenOnHash from "@/components/OpenOnHash";
import { cardOrds, type Flashcard } from "@/lib/flashcards";

// Bottom-of-entry dropdown listing every Anki card made from this entry (one
// row per Anki card, so a cloze note with two deletions shows twice), with a
// download of just this entry's deck.
export function EntryCardsDropdown({ cards, deckKey, label, isAdmin }: { cards: Flashcard[]; deckKey: string; label: string; isAdmin: boolean }) {
  const rows = cards.flatMap((c) => cardOrds(c).map((ord) => ({ c, ord })));
  const drafts = cards.some((c) => !c.published);
  return (
    <details className="card entry-drop" id="cards">
      <summary className="entry-drop-summary">
        <span><span className="chev" aria-hidden="true">›</span>Flashcards</span>
        <span className="tab-count">{rows.length}</span>
      </summary>
      <div className="stack" style={{ gap: 14, marginTop: 12 }}>
        {rows.length === 0 ? (
          <p className="small muted" style={{ margin: 0 }}>No cards yet.</p>
        ) : (
          <>
            <AnkiExport decks={[{ key: deckKey, label }]} drafts={isAdmin && drafts} compact />
            {isAdmin && drafts && <p className="small muted" style={{ margin: 0 }}>These cards are drafts, so the download includes drafts. Don&apos;t share it until they&apos;re published.</p>}
            <ol className="entry-card-list">
              {rows.map(({ c, ord }) => (
                <li key={`${c.id}-${ord}`}>
                  <div className="row small" style={{ gap: 6, marginBottom: 4 }}>
                    <span className="tag tag-plain">{c.kind === "occlusion" ? "Image occlusion" : c.kind === "cloze" ? "Cloze" : "Basic"}</span>
                    {!c.published && <span className="tag tag-draft">Draft</span>}
                  </div>
                  <FlashcardFace card={c} ord={ord} reveal={false} />
                  <details className="entry-answer">
                    <summary className="small">Show answer</summary>
                    {c.kind === "basic" ? (
                      <div className="fc-face"><p className="fc-answer">{c.back}</p>{c.extra && <p className="fc-extra">{c.extra}</p>}</div>
                    ) : (
                      <FlashcardFace card={c} ord={ord} reveal={true} />
                    )}
                  </details>
                </li>
              ))}
            </ol>
          </>
        )}
      </div>
    </details>
  );
}

// Wraps the references list in a dropdown; citation links like [3] open it.
export function ReferencesDropdown({ count, children }: { count: number; children: React.ReactNode }) {
  return (
    <details className="card entry-drop" id="sources">
      <summary className="entry-drop-summary">
        <span><span className="chev" aria-hidden="true">›</span>References and citations</span>
        <span className="tab-count">{count}</span>
      </summary>
      <div className="stack" style={{ gap: 10, marginTop: 12 }}>{children}</div>
      <OpenOnHash prefix="src-" />
    </details>
  );
}
