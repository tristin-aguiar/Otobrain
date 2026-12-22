"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import VoiceRecorder, { type Recording } from "@/components/VoiceRecorder";
import { saveReflection } from "@/lib/journal-actions";
import { transcribe } from "@/lib/transcribe";

// Type, talk, or both. A failed save keeps the words and the recording on the page.
export default function ReflectionComposer({ userId, today, prompt }: { userId: string; today: string; prompt?: string }) {
  const router = useRouter();
  const [body, setBody] = useState("");
  const [day, setDay] = useState(today);
  const [rec, setRec] = useState<Recording | null>(null);
  const [recording, setRecording] = useState(false);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const [toText, setToText] = useState(true);
  const [transcript, setTranscript] = useState("");
  const [hearing, setHearing] = useState(""); // progress while turning voice into text
  const [heard, setHeard] = useState<"" | "ok" | "nothing" | "failed">("");
  const job = useRef<{ cancel: () => void } | null>(null);
  const uploaded = useRef<{ rec: Recording; path: string } | null>(null);
  const dirty = !!body.trim() || !!rec || recording;

  useEffect(() => {
    if (!dirty) return;
    const warn = (e: BeforeUnloadEvent) => { e.preventDefault(); };
    window.addEventListener("beforeunload", warn);
    return () => window.removeEventListener("beforeunload", warn);
  }, [dirty]);

  useEffect(() => {
    setToText(localStorage.getItem("journal-voice-text") !== "off");
    return () => job.current?.cancel();
  }, []);

  function stopHearing() {
    job.current?.cancel();
    job.current = null;
    setHearing("");
  }

  async function hear(r: Recording) {
    stopHearing();
    setHeard("");
    const t = transcribe(r.blob, (s) => { if (job.current === t) setHearing(s); });
    job.current = t;
    setHearing("Getting your recording ready…");
    try {
      const text = await t.text;
      if (job.current !== t) return;
      setTranscript(text);
      setHeard(text ? "ok" : "nothing");
    } catch (e) {
      if (job.current !== t) return;
      console.warn("Voice to text failed:", e);
      setHeard("failed");
    }
    job.current = null;
    setHearing("");
  }

  const bucket = () => createClient().storage.from("journal-audio");

  function changeRec(r: Recording | null) {
    // A recording that was uploaded but never saved shouldn't linger.
    if (!r && uploaded.current) { void bucket().remove([uploaded.current.path]); uploaded.current = null; }
    stopHearing();
    setTranscript("");
    setHeard("");
    setRec(r);
    setMsg(null);
    if (r && toText) void hear(r);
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
      const res = await saveReflection({ day, body, transcript, prompt: prompt || "", audioPath, audioSeconds: rec ? rec.seconds : null });
      if (res.error) return setMsg({ kind: "error", text: res.error });
      uploaded.current = null;
      if (rec) URL.revokeObjectURL(rec.url);
      const waiting = !!job.current;
      stopHearing();
      setTranscript("");
      setHeard("");
      setRec(null);
      setBody("");
      setDay(today);
      setMsg({ kind: "ok", text: waiting ? "Saved to your journal. Press “Turn into text” on the entry when you want the words." : "Saved to your journal." });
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
      {rec ? (
        <>
          {hearing && <span className="small muted" role="status">{hearing}</span>}
          {heard === "ok" && (
            <label className="field">
              What you said (fix anything it misheard)
              <textarea rows={6} value={transcript} onChange={(e) => setTranscript(e.target.value)} maxLength={40000} disabled={busy} />
            </label>
          )}
          {heard === "nothing" && <span className="small" role="status">No words were heard. Play it back to check the microphone.</span>}
          {heard === "failed" && <span className="small" role="alert">This device couldn&apos;t turn it into text. Save the recording, then press “Turn into text” on the entry from a computer.</span>}
          {!hearing && heard !== "ok" && <button type="button" className="btn btn-sm" style={{ alignSelf: "flex-start" }} onClick={() => hear(rec)} disabled={busy}>{heard ? "Try again" : "Turn into text"}</button>}
        </>
      ) : (
        <label className="check small">
          <input type="checkbox" checked={toText} onChange={(e) => { setToText(e.target.checked); localStorage.setItem("journal-voice-text", e.target.checked ? "on" : "off"); }} />
          <span>Turn my voice into text. It happens on this device. The first time downloads about 90 MB, so use Wi-Fi.</span>
        </label>
      )}
      <label className="field">
        {rec ? "Add a note (optional)" : "Or write it"}
        <textarea rows={4} value={body} onChange={(e) => setBody(e.target.value)} maxLength={20000} disabled={busy} />
      </label>
      <div className="row">
        <button type="button" className="btn btn-primary" onClick={save} disabled={busy || recording || (!body.trim() && !rec)}>{busy ? "Saving…" : hearing ? "Save without waiting" : "Save reflection"}</button>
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
