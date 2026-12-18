import { clozeParts, occlusionSvg, FIGURES, type Flashcard } from "@/lib/flashcards";

// One side of a flashcard. Cloze cards hide one deletion; occlusion cards hide
// every labelled region and highlight the one being asked (hide all, guess one).
export default function FlashcardFace({ card, ord, reveal }: { card: Flashcard; ord: number; reveal: boolean }) {
  if (card.kind === "occlusion" && card.occlusion) {
    const fig = FIGURES[card.occlusion.figure];
    return (
      <div className="fc-face">
        <p className="fc-prompt">{card.front || "Name the highlighted structure."}</p>
        <div className="fc-figure" role="img" aria-label={reveal ? `${fig?.title}: ${card.back} shown` : `${fig?.title} with the asked structure highlighted`}
          dangerouslySetInnerHTML={{ __html: occlusionSvg(card.occlusion, reveal) }} />
        {reveal && <p className="fc-answer">{card.back}</p>}
        {reveal && card.extra && <p className="fc-extra">{card.extra}</p>}
      </div>
    );
  }
  if (card.kind === "cloze") {
    return (
      <div className="fc-face">
        <p className="fc-text">
          {clozeParts(card.front, ord, reveal).map((p, i) =>
            p.kind === "plain" ? <span key={i}>{p.text}</span>
            : p.kind === "hidden" ? <span key={i} className="fc-blank">[{p.hint || "…"}]</span>
            : p.kind === "answer" ? <mark key={i} className="fc-revealed">{p.text}</mark>
            : <span key={i}>{p.text}</span>
          )}
        </p>
        {reveal && card.extra && <p className="fc-extra">{card.extra}</p>}
      </div>
    );
  }
  return (
    <div className="fc-face">
      <p className="fc-text">{card.front}</p>
      {reveal && <><hr className="fc-rule" /><p className="fc-answer">{card.back}</p></>}
      {reveal && card.extra && <p className="fc-extra">{card.extra}</p>}
    </div>
  );
}
