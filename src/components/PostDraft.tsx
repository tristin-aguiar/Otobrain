"use client";

import { useEffect, useState } from "react";
import CopyButton from "@/components/CopyButton";
import { savePost } from "@/lib/journal-actions";

export default function PostDraft({ kind, id, saved, fresh }: { kind: "book" | "workout"; id: number; saved: string; fresh: string }) {
  const [text, setText] = useState(saved || fresh);
  const [kept, setKept] = useState(saved || fresh);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState("");
  const [canShare, setCanShare] = useState(false);
  useEffect(() => setCanShare(typeof navigator.share === "function"), []);
  const dirty = text !== kept;
  useEffect(() => {
    if (!dirty) return;
    const warn = (e: BeforeUnloadEvent) => { e.preventDefault(); };
    window.addEventListener("beforeunload", warn);
    return () => window.removeEventListener("beforeunload", warn);
  }, [dirty]);

  async function save() {
    setBusy(true);
    setMsg("");
    try {
      const { error } = await savePost(kind, id, text);
      if (error) return setMsg(error);
      setKept(text);
      setMsg("Draft saved.");
    } catch {
      setMsg("Couldn't save the draft. Your words are still here, so try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="card">
      <label className="field">
        Your post
        <textarea rows={14} value={text} onChange={(e) => { setText(e.target.value); setMsg(""); }} maxLength={10000} />
      </label>
      <span className="small muted">{text.length.toLocaleString("en-US")} characters</span>
      <div className="row">
        <button type="button" className="btn btn-primary" onClick={save} disabled={busy}>{busy ? "Saving…" : "Save draft"}</button>
        <CopyButton text={text} label="Copy post" />
        {canShare && <button type="button" className="btn btn-sm" onClick={() => { navigator.share({ text }).catch(() => {}); }}>Share…</button>}
        {text !== fresh && <button type="button" className="btn btn-sm" onClick={() => { setText(fresh); setMsg("Rebuilt from your log. Save to keep it."); }}>Start over from my log</button>}
      </div>
      {msg && <span className="small" role="status">{msg}</span>}
      <p className="small muted" style={{ margin: 0 }}>Nothing is posted for you. Check that it names no patient, hospital or coworker before you share it.</p>
    </section>
  );
}
