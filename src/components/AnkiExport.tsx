"use client";

import { useState } from "react";
import { exportCards } from "@/lib/study-actions";

// Builds the .apkg in the browser, so nothing is sent to another service.
export default function AnkiExport({ decks, drafts, compact }: { decks: { key: string; label: string }[]; drafts: boolean; compact?: boolean }) {
  const [deck, setDeck] = useState(decks[0]?.key || "all");
  const [status, setStatus] = useState("");
  const [busy, setBusy] = useState(false);

  const run = async () => {
    setBusy(true); setStatus("Collecting cards…");
    try {
      const items = await exportCards(deck, drafts);
      if (!items.length) { setStatus("This deck has no cards to export yet."); return; }
      setStatus(`Packaging ${items.length} cards…`);
      const [{ default: initSqlJs }, { buildApkg }] = await Promise.all([import("sql.js"), import("@/lib/anki/build-apkg")]);
      const SQL = await initSqlJs({ locateFile: () => "/sql-wasm.wasm" });
      const bytes = buildApkg(SQL, items, { origin: window.location.origin });
      const blob = new Blob([bytes as BlobPart], { type: "application/octet-stream" });
      const a = document.createElement("a");
      const label = decks.find((d) => d.key === deck)?.label || "deck";
      a.href = URL.createObjectURL(blob);
      a.download = `Otobrain - ${label.replace(/[^\w &-]+/g, "")}.apkg`;
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 5000);
      setStatus(`Downloaded ${items.length} cards. Open the file with Anki to import it.`);
    } catch (e) {
      setStatus("Export failed: " + String((e as Error).message || e));
    } finally {
      setBusy(false);
    }
  };

  if (compact) {
    return (
      <div className="row" style={{ gap: 10 }}>
        <button className="btn btn-sm btn-primary" onClick={run} disabled={busy}>Download Anki deck (.apkg)</button>
        {status && <span className="small muted" role="status">{status}</span>}
      </div>
    );
  }

  return (
    <div className="card stack" style={{ gap: 12, maxWidth: 640 }}>
      <label className="field">Deck
        <select value={deck} onChange={(e) => setDeck(e.target.value)}>
          {decks.map((d) => <option key={d.key} value={d.key}>{d.label}</option>)}
        </select>
      </label>
      <div className="row"><button className="btn btn-primary" onClick={run} disabled={busy}>Download .apkg</button></div>
      {status && <p className="small muted" role="status" style={{ margin: 0 }}>{status}</p>}
    </div>
  );
}
