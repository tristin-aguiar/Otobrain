"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { saveTranscript } from "@/lib/journal-actions";
import { transcribe } from "@/lib/transcribe";

// For a recording that was saved before its text was ready.
export default function TranscribeButton({ id, audio }: { id: number; audio: string }) {
  const router = useRouter();
  const [status, setStatus] = useState("");
  const [err, setErr] = useState("");
  const job = useRef<{ cancel: () => void } | null>(null);
  useEffect(() => () => job.current?.cancel(), []);

  async function run() {
    setErr("");
    setStatus("Fetching the recording…");
    try {
      const res = await fetch(audio);
      if (!res.ok) throw new Error();
      const t = transcribe(await res.blob(), setStatus);
      job.current = t;
      setStatus("Getting the recording ready…");
      const text = await t.text;
      if (!text) return setErr("No words were heard in this recording.");
      const saved = await saveTranscript(id, text);
      if (saved.error) return setErr(saved.error);
      router.refresh();
    } catch (e) {
      console.warn("Voice to text failed:", e);
      setErr("Couldn't turn this into text here. Reload and try again, or open it on a computer. The recording is safe.");
    } finally {
      setStatus("");
    }
  }

  return (
    <div className="row">
      <button type="button" className="btn btn-sm" onClick={run} disabled={!!status}>Turn into text</button>
      {status && <span className="small muted" role="status">{status}</span>}
      {err && <span className="small" role="alert">{err}</span>}
    </div>
  );
}
