"use client";

import { useCallback, useEffect, useRef, useState } from "react";

export type Recording = { blob: Blob; url: string; seconds: number; ext: string };

const MAX_SECONDS = 15 * 60;
const MAX_BYTES = 25 * 1024 * 1024;

// AAC in MP4 plays on every phone and computer, so prefer it.
const TYPES = ["audio/mp4;codecs=mp4a.40.2", "audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/ogg;codecs=opus"];
const EXT: Record<string, string> = { "audio/mp4": "m4a", "audio/x-m4a": "m4a", "audio/m4a": "m4a", "audio/aac": "aac", "audio/mpeg": "mp3", "audio/webm": "webm", "audio/ogg": "ogg", "audio/wav": "wav", "audio/x-wav": "wav" };
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s) % 60).padStart(2, "0")}`;

// Records in the browser. Nothing leaves the device until the reflection is saved.
export default function VoiceRecorder({ value, onChange, onActive, disabled }: { value: Recording | null; onChange: (r: Recording | null) => void; onActive: (active: boolean) => void; disabled?: boolean }) {
  const [state, setState] = useState<"idle" | "asking" | "recording" | "paused">("idle");
  const [elapsed, setElapsed] = useState(0);
  const [err, setErr] = useState("");
  const rec = useRef<MediaRecorder | null>(null);
  const stream = useRef<MediaStream | null>(null);
  const chunks = useRef<Blob[]>([]);
  const total = useRef(0); // milliseconds recorded before the current stretch
  const since = useRef<number | null>(null);
  const alive = useRef(true);

  const spent = () => total.current + (since.current ? performance.now() - since.current : 0);
  const release = useCallback(() => {
    stream.current?.getTracks().forEach((t) => t.stop());
    stream.current = null;
    rec.current = null;
  }, []);

  useEffect(() => {
    alive.current = true;
    return () => {
      alive.current = false;
      if (rec.current && rec.current.state !== "inactive") rec.current.stop();
      release();
    };
  }, [release]);

  useEffect(() => {
    if (state !== "recording") return;
    const t = setInterval(() => {
      const s = spent() / 1000;
      setElapsed(s);
      if (s >= MAX_SECONDS) rec.current?.stop();
    }, 250);
    return () => clearInterval(t);
  }, [state]);

  async function start() {
    setErr("");
    if (!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === "undefined") {
      return setErr("This browser can't record. Record in your phone's voice memo app, then choose the file below.");
    }
    setState("asking");
    onActive(true);
    try {
      const s = await navigator.mediaDevices.getUserMedia({ audio: true });
      if (!alive.current) return s.getTracks().forEach((t) => t.stop());
      stream.current = s;
      const mimeType = TYPES.find((t) => MediaRecorder.isTypeSupported(t));
      const r = new MediaRecorder(s, { ...(mimeType ? { mimeType } : {}), audioBitsPerSecond: 64000 });
      chunks.current = [];
      total.current = 0;
      r.ondataavailable = (e) => { if (e.data.size) chunks.current.push(e.data); };
      // Also runs when the phone ends the recording itself, such as for a call.
      r.onstop = () => {
        const seconds = spent() / 1000;
        since.current = null;
        const type = (r.mimeType || mimeType || "audio/webm").split(";")[0];
        const blob = new Blob(chunks.current, { type });
        release();
        if (!alive.current) return;
        setState("idle");
        onActive(false);
        if (!blob.size) return setErr("Nothing was recorded. Close and reopen Otobrain, then try again, or choose a voice memo below.");
        onChange({ blob, url: URL.createObjectURL(blob), seconds, ext: EXT[type] || "webm" });
      };
      r.start(1000);
      rec.current = r;
      since.current = performance.now();
      setElapsed(0);
      setState("recording");
    } catch (e) {
      release();
      setState("idle");
      onActive(false);
      const name = e instanceof DOMException ? e.name : "";
      setErr(
        name === "NotAllowedError" ? "Otobrain isn't allowed to use the microphone. Turn it on in your browser or phone settings, then try again."
        : name === "NotFoundError" ? "No microphone found on this device."
        : "The microphone didn't start. Close and reopen Otobrain, or choose a voice memo below."
      );
    }
  }

  function pause() {
    rec.current?.pause();
    total.current = spent();
    since.current = null;
    setState("paused");
  }
  function resume() {
    rec.current?.resume();
    since.current = performance.now();
    setState("recording");
  }

  function onFile(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    e.target.value = "";
    if (!file) return;
    setErr("");
    const ext = EXT[file.type];
    if (!ext) return setErr("Choose an audio file: M4A, MP3, WAV, OGG or WebM.");
    if (file.size > MAX_BYTES) return setErr("That recording is over 25 MB.");
    const url = URL.createObjectURL(file);
    const probe = new Audio(url);
    const done = (seconds: number) => onChange({ blob: file, url, seconds, ext });
    probe.onloadedmetadata = () => done(Number.isFinite(probe.duration) ? probe.duration : 0);
    probe.onerror = () => done(0);
  }

  if (value) {
    return (
      <div className="rec-box">
        <audio controls src={value.url} style={{ width: "100%" }} aria-label="Your recording" />
        <div className="row">
          <span className="small muted">{value.seconds ? mmss(value.seconds) : "Recording"} · saved only when you press Save</span>
          <button type="button" className="btn btn-sm" disabled={disabled} onClick={() => { URL.revokeObjectURL(value.url); onChange(null); }}>Discard</button>
        </div>
      </div>
    );
  }

  const live = state === "recording" || state === "paused";
  return (
    <div className="rec-box">
      {live ? (
        <div className="row">
          <span className={"rec-dot" + (state === "recording" ? " on" : "")} aria-hidden="true" />
          <span className="rec-time">{mmss(elapsed)}</span>
          <span className="small muted" role="status">{state === "recording" ? "Recording" : "Paused"}</span>
          <span style={{ flex: 1 }} />
          <button type="button" className="btn" onClick={state === "recording" ? pause : resume}>{state === "recording" ? "Pause" : "Resume"}</button>
          <button type="button" className="btn btn-primary" onClick={() => rec.current?.stop()}>Stop</button>
        </div>
      ) : (
        <div className="row">
          <button type="button" className="btn rec-start" onClick={start} disabled={disabled || state === "asking"}>
            <svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round"><rect x="7" y="2.5" width="6" height="10" rx="3" /><path d="M4 9.5a6 6 0 0 0 12 0M10 15.5V18" /></svg>
            {state === "asking" ? "Waiting for the microphone…" : "Record my voice"}
          </button>
          <label className="rec-file small">
            <input type="file" accept="audio/*" onChange={onFile} disabled={disabled} />
            or choose a voice memo
          </label>
        </div>
      )}
      {err && <div className="warn" role="alert">{err}</div>}
    </div>
  );
}
