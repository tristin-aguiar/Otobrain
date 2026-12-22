import type { Reply } from "@/workers/transcribe.worker";

const RATE = 16000; // what the model listens at

// One 16 kHz channel, decoded by the browser.
async function samples(blob: Blob): Promise<Float32Array> {
  const audio = await new OfflineAudioContext(1, 1, RATE).decodeAudioData(await blob.arrayBuffer());
  const out = new Float32Array(audio.length);
  for (let c = 0; c < audio.numberOfChannels; c++) {
    const data = audio.getChannelData(c);
    for (let i = 0; i < out.length; i++) out[i] += data[i] / audio.numberOfChannels;
  }
  return out;
}

// The model makes up words when it hears nothing, so don't ask it about silence.
const silent = (x: Float32Array) => {
  let peak = 0;
  for (let i = 0; i < x.length; i++) peak = Math.max(peak, Math.abs(x[i]));
  return peak < 0.01;
};

// Turns a recording into text on this device. Each run gets its own worker,
// which is closed afterwards to hand the memory back to the phone.
export function transcribe(blob: Blob, onStatus: (s: string) => void): { text: Promise<string>; cancel: () => void } {
  let worker: Worker | undefined;
  let cancelled = false;
  // onStatus is first called after this function has returned.
  const text = (async () => {
    const audio = await samples(blob);
    if (silent(audio)) return "";
    if (cancelled) throw new Error("cancelled");
    const w = (worker = new Worker(new URL("../workers/transcribe.worker.ts", import.meta.url), { type: "module" }));
    try {
      return await new Promise<string>((resolve, reject) => {
        w.onerror = (e) => reject(new Error(e.message || "The speech tool stopped."));
        w.onmessage = ({ data }: MessageEvent<Reply>) => {
          if (data.type === "download") onStatus(data.percent < 100 ? `Loading the speech tool… ${data.percent}%` : "Starting the speech tool…");
          else if (data.type === "listening") onStatus("Turning your voice into text…");
          else if (data.type === "done") resolve(data.text.replace(/\[[^\]]*\]|\([^)]*(music|silence|noise)[^)]*\)/gi, " ").replace(/\s+/g, " ").trim());
          else reject(new Error(data.message));
        };
        w.postMessage(audio, [audio.buffer]);
      });
    } finally {
      w.terminate();
    }
  })();
  return { text, cancel: () => { cancelled = true; worker?.terminate(); } };
}
