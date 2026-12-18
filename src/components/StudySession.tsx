"use client";

import Link from "next/link";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import FlashcardFace from "@/components/FlashcardFace";
import { previewIntervals, RATINGS, STATE_LABEL, type QueueItem } from "@/lib/flashcards";
import { fetchQueue, flagCard, rateCard, suspendCard } from "@/lib/study-actions";

type Stats = Awaited<ReturnType<typeof fetchQueue>>["stats"];

const LEARNING_WINDOW_MS = 20 * 60 * 1000; // show again this session if due within 20 minutes

export default function StudySession({ deck, deckLabel, drafts }: { deck: string; deckLabel: string; drafts: boolean }) {
  const [queue, setQueue] = useState<QueueItem[] | null>(null);
  const [stats, setStats] = useState<Stats | null>(null);
  const [retention, setRetention] = useState(0.9);
  const [reveal, setReveal] = useState(false);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState({ reviewed: 0, again: 0 });
  const [flagOpen, setFlagOpen] = useState(false);
  const [flagNote, setFlagNote] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const shownAt = useRef(Date.now());

  useEffect(() => {
    fetchQueue(deck, drafts, new Date().getTimezoneOffset())
      .then((r) => { setQueue(r.items); setStats(r.stats); setRetention(r.settings.retention); })
      .catch((e) => setError(String(e.message || e)));
  }, [deck, drafts]);

  const item = queue?.[0];
  const intervals = useMemo(() => (item ? previewIntervals(item.state, retention) : null), [item, retention]);

  useEffect(() => { shownAt.current = Date.now(); setReveal(false); setFlagOpen(false); setNotice(""); }, [item?.card.id, item?.ord, done.reviewed]);

  const rate = useCallback(async (rating: number) => {
    if (!item || busy) return;
    setBusy(true);
    try {
      const next = await rateCard(item.card.id, item.ord, rating, Date.now() - shownAt.current);
      setDone((d) => ({ reviewed: d.reviewed + 1, again: d.again + (rating === 1 ? 1 : 0) }));
      setQueue((q) => {
        if (!q) return q;
        const rest = q.slice(1);
        // Short learning steps come back in this session, after a few other cards.
        if (new Date(next.due).getTime() - Date.now() < LEARNING_WINDOW_MS) {
          const back = { ...q[0], state: next };
          rest.splice(Math.min(rest.length, 4), 0, back);
        }
        return rest;
      });
    } catch (e) {
      setError(String((e as Error).message || e));
    } finally {
      setBusy(false);
    }
  }, [item, busy]);

  const suspend = async () => {
    if (!item) return;
    await suspendCard(item.card.id, item.ord, true);
    setQueue((q) => (q ? q.slice(1) : q));
  };

  const submitFlag = async () => {
    if (!item) return;
    try {
      await flagCard(item.card.id, flagNote);
      setFlagOpen(false); setFlagNote(""); setNotice("Thanks. The card was flagged for review.");
    } catch (e) {
      setNotice(String((e as Error).message || e));
    }
  };

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (flagOpen || !item) return;
      const t = e.target as HTMLElement;
      if (t && ["INPUT", "TEXTAREA"].includes(t.tagName)) return;
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (!reveal) setReveal(true); else rate(3); }
      else if (reveal && ["1", "2", "3", "4"].includes(e.key)) rate(Number(e.key));
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [reveal, item, rate, flagOpen]);

  if (error) return <div className="warn">{error}</div>;
  if (!queue || !stats) return <div className="empty">Loading your cards…</div>;

  if (!item) {
    return (
      <div className="card fc-done">
        <h2>{done.reviewed ? "Done for now" : "Nothing due"}</h2>
        <p className="muted">
          {done.reviewed
            ? `You reviewed ${done.reviewed} card${done.reviewed === 1 ? "" : "s"}${done.again ? `, and ${done.again} will come back soon` : ""}.`
            : stats.total === 0
              ? "This deck has no cards yet."
              : "No reviews are due and you've reached today's new-card limit for this deck."}
        </p>
        <div className="row"><Link className="btn btn-primary" href="/study">Back to Study</Link></div>
      </div>
    );
  }

  const left = queue.length;
  return (
    <div className="fc-session">
      <div className="between small muted">
        <span>{deckLabel}</span>
        <span aria-live="polite">{left} left · {done.reviewed} done</span>
      </div>
      {stats.backlog && done.reviewed === 0 && (
        <div className="warn small">You have {stats.dueNow} overdue reviews. Today shows the {stats.reviewCap} most overdue and pauses new cards until the backlog clears, so it never piles up all at once.</div>
      )}
      <article className={"card fc-card" + (reveal ? " revealed" : "")} aria-live="polite">
        <div className="row small" style={{ gap: 6 }}>
          <span className="tag tag-plain">{item.card.kind === "occlusion" ? "Image occlusion" : item.card.kind === "cloze" ? "Cloze" : "Basic"}</span>
          <span className="tag tag-plain">{STATE_LABEL[item.state?.state ?? 0]}</span>
          {!item.card.published && <span className="tag tag-draft">Draft</span>}
        </div>
        <FlashcardFace card={item.card} ord={item.ord} reveal={reveal} />
        {reveal && item.entry.slug && (
          <p className="small muted fc-source">
            From <Link href={`/${item.entry.section}/${item.entry.slug}`} target="_blank">{item.entry.name}</Link>, a source-checked entry.
          </p>
        )}
      </article>

      {!reveal ? (
        <button className="btn btn-primary fc-show" onClick={() => setReveal(true)}>Show answer <kbd>Space</kbd></button>
      ) : (
        <div className="fc-ratings" role="group" aria-label="How well did you remember?">
          {RATINGS.map((r) => (
            <button key={r.value} className={"btn fc-rate fc-rate-" + r.value} onClick={() => rate(r.value)} disabled={busy}>
              <span>{r.label}</span>
              <span className="small muted">{intervals?.[r.value]}</span>
              <kbd className="hide-sm">{r.key}</kbd>
            </button>
          ))}
        </div>
      )}

      <div className="row small" style={{ justifyContent: "space-between" }}>
        <span className="row" style={{ gap: 12 }}>
          <button className="linkish" onClick={() => setFlagOpen((v) => !v)}>Report an error</button>
          <button className="linkish" onClick={suspend}>Suspend card</button>
        </span>
        {notice && <span className="muted">{notice}</span>}
      </div>
      {flagOpen && (
        <div className="card stack" style={{ gap: 8 }}>
          <label className="field">What looks wrong?
            <textarea rows={3} value={flagNote} onChange={(e) => setFlagNote(e.target.value)} placeholder="e.g. The answer conflicts with the 2018 guideline" />
          </label>
          <div className="row"><button className="btn btn-primary btn-sm" onClick={submitFlag}>Send report</button></div>
        </div>
      )}
    </div>
  );
}
