"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import VoiceRecorder, { type Recording } from "@/components/VoiceRecorder";
import { saveReflection } from "@/lib/journal-actions";

// Type, talk, or both. A failed save keeps the words and the recording on the page.
export default function ReflectionComposer({ userId, today, prompt }: { userId: string; today: string; prompt?: string }) {
  const router = useRouter();
  const [body, setBody] = useState("");
  const [day, setDay] = useState(today);
  const [rec, setRec] = useState<Recording | null>(null);
  const [recording, setRecording] = useState(false);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const uploaded = useRef<{ rec: Recording; path: string } | null>(null);
  const dirty = !!body.trim() || !!rec || recording;

  useEffect(() => {
    if (!dirty) return;
    const warn = (e: BeforeUnloadEvent) => { e.preventDefault(); };
    window.addEventListener("beforeunload", warn);
    return () => window.removeEventListener("beforeunload", warn);
  }, [dirty]);

  const bucket = () => createClient().storage.from("journal-audio");

  function changeRec(r: Recording | null) {
    // A recording that was uploaded but never saved shouldn't linger.
    if (!r && uploaded.current) { void bucket().remove([uploaded.current.path]); uploaded.current = null; }
    setRec(r);
    setMsg(null);
  }

  async function save() {
    setBusy(true);
    setMsg(null);
    try {
      let audioPath: string | null = null;
      if (rec) {
        if (uploaded.current?.rec !== rec) {
          const path = `${userId}/${crypto.randomUUID()}.${rec.ext}`;
          const { error } = await bucket().upload(path, rec.blob, { contentType: rec.blob.type });
          if (error) return setMsg({ kind: "error", text: "Couldn't upload the recording. It's still here, so check your connection and press Save again." });
          uploaded.current = { rec, path };
        }
        audioPath = uploaded.current!.path;
      }
      const res = await saveReflection({ day, body, prompt: prompt || "", audioPath, audioSeconds: rec ? rec.seconds : null });
      if (res.error) return setMsg({ kind: "error", text: res.error });
      uploaded.current = null;
      if (rec) URL.revokeObjectURL(rec.url);
      setRec(null);
      setBody("");
      setDay(today);
      setMsg({ kind: "ok", text: "Saved to your journal." });
      router.refresh();
    } catch {
      setMsg({ kind: "error", text: "Couldn't save. Nothing was lost, so check your connection and press Save again." });
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="card" aria-label="New reflection">
      <h2 className="serif" style={{ fontSize: 20, fontWeight: 600, lineHeight: 1.35 }}>{prompt || "What's on your mind today?"}</h2>
      <VoiceRecorder value={rec} onChange={changeRec} onActive={setRecording} disabled={busy} />
      <label className="field">
        Or write it
        <textarea rows={4} value={body} onChange={(e) => setBody(e.target.value)} maxLength={20000} disabled={busy} />
      </label>
      <div className="row">
        <button type="button" className="btn btn-primary" onClick={save} disabled={busy || recording || (!body.trim() && !rec)}>{busy ? "Saving…" : "Save reflection"}</button>
        <label className="field" style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
          For
          <input type="date" value={day} max={today} onChange={(e) => setDay(e.target.value || today)} disabled={busy} />
        </label>
      </div>
      {msg && <div className={msg.kind === "ok" ? "small" : "warn"} role={msg.kind === "ok" ? "status" : "alert"} style={msg.kind === "ok" ? { color: "var(--ok)", fontWeight: 600 } : undefined}>{msg.text}</div>}
      <p className="small muted" style={{ margin: 0 }}>Leave out anything that could identify a patient, in writing or out loud.</p>
    </section>
  );
}
