"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import { recordFile } from "@/lib/program-actions";
import { MATERIAL_ACCEPT, MATERIAL_MAX_MB } from "@/lib/program-events";

// Admin upload of slides, handouts or articles for a program event.
export default function MaterialUpload({ eventId }: { eventId: number }) {
  const router = useRouter();
  const [title, setTitle] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  async function onFile(e: React.ChangeEvent<HTMLInputElement>) {
    const input = e.target;
    const file = input.files?.[0];
    if (!file) return;
    if (file.size > MATERIAL_MAX_MB * 1024 * 1024) return setErr(`That file is over ${MATERIAL_MAX_MB} MB.`);
    setBusy(true);
    setErr("");
    const safe = file.name.replace(/[^A-Za-z0-9._-]+/g, "-").slice(-120);
    const path = `${eventId}/${Date.now()}-${safe}`;
    const { error } = await createClient().storage.from("program-materials").upload(path, file, { contentType: file.type || undefined });
    if (error) {
      setErr(/mime|type/i.test(error.message) ? "That file type isn't allowed. Use PDF, PowerPoint, Word, Excel, PNG, JPG or MP4." : error.message);
    } else {
      try {
        await recordFile(eventId, path, file.name, title);
        setTitle("");
        router.refresh();
      } catch {
        setErr("Couldn't attach that file. Try again.");
      }
    }
    input.value = "";
    setBusy(false);
  }
  return (
    <div className="stack" style={{ gap: 8 }}>
      <label className="field">
        Name shown to residents (optional)
        <input value={title} onChange={(e) => setTitle(e.target.value)} maxLength={300} placeholder="e.g. Slides: thyroid nodules" />
      </label>
      <label className="upload-box">
        <input type="file" accept={MATERIAL_ACCEPT} onChange={onFile} disabled={busy} style={{ position: "absolute", inset: 0, opacity: 0, cursor: "pointer" }} />
        <span style={{ fontWeight: 600 }}>{busy ? "Uploading…" : "Choose a file to upload"}</span>
        <span className="small muted">PDF, PowerPoint, Word, Excel, images or MP4 · up to {MATERIAL_MAX_MB} MB</span>
      </label>
      {err && <div className="warn" role="alert">{err}</div>}
    </div>
  );
}
