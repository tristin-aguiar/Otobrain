// Speech to text on this device. The model and engine are downloaded once and
// kept by the browser; the recording itself is never sent anywhere.
import { env, pipeline, type AutomaticSpeechRecognitionPipeline } from "@huggingface/transformers";

// Pinned, so the model can't change underneath us.
const MODEL = "Xenova/whisper-base.en";
const REVISION = "95bf40a508535962c6483ead40270b2e32267508";

env.allowLocalModels = false;
// Serve the engine from Otobrain, not from the library's default CDN.
env.backends.onnx.wasm!.wasmPaths = {
  mjs: new URL("onnxruntime-web/ort-wasm-simd-threaded.mjs", import.meta.url).href,
  wasm: new URL("onnxruntime-web/ort-wasm-simd-threaded.wasm", import.meta.url).href,
};

export type Reply = { type: "download"; percent: number } | { type: "listening" } | { type: "done"; text: string } | { type: "error"; message: string };
const send = (r: Reply) => self.postMessage(r);

self.onmessage = async (e: MessageEvent<Float32Array>) => {
  try {
    const run = (await pipeline("automatic-speech-recognition", MODEL, {
      revision: REVISION,
      device: "wasm",
      dtype: "q8",
      progress_callback: (p) => { if (p.status === "progress_total") send({ type: "download", percent: Math.floor(p.progress) }); },
    })) as AutomaticSpeechRecognitionPipeline;
    send({ type: "listening" });
    const out = await run(e.data, { chunk_length_s: 30, stride_length_s: 5 });
    send({ type: "done", text: (Array.isArray(out) ? out.map((o) => o.text).join(" ") : out.text).trim() });
  } catch (err) {
    send({ type: "error", message: err instanceof Error ? err.message : String(err) });
  }
};
