// Shared flashcard helpers: card shapes, cloze parsing, occlusion figures and
// the FSRS scheduler. Used on the server (queue, rating) and in the browser
// (review screen, interval preview, Anki export).

import { fsrs, generatorParameters, createEmptyCard, type Card as FsrsCard, type Grade } from "ts-fsrs";
import { larynxSuperiorView } from "@/lib/figures/larynx-superior-view";

export type CardKind = "cloze" | "basic" | "occlusion";
export type Occlusion = { figure: string; target: string; masks: string[] };

export type Flashcard = {
  id: number;
  key: string;
  item_type: "pathology" | "basic_science";
  item_id: number;
  kind: CardKind;
  front: string;
  back: string;
  extra: string;
  occlusion: Occlusion | null;
  source_line: string | null;
  tags: string[];
  published: boolean;
  sort: number;
};

export type CardState = {
  card_id: number;
  ord: number;
  due: string;
  stability: number;
  difficulty: number;
  elapsed_days: number;
  scheduled_days: number;
  learning_steps: number;
  reps: number;
  lapses: number;
  state: number;
  last_review: string | null;
  suspended: boolean;
};

// One reviewable item: a card plus its cloze number and the user's state.
export type QueueItem = {
  card: Flashcard;
  ord: number;
  state: CardState | null;
  entry: { section: "pathology" | "basic-science"; slug: string; name: string };
};

// ---------- Cloze ----------------------------------------------------------

const CLOZE = /\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}/g;

export function clozeOrds(text: string): number[] {
  const set = new Set<number>();
  for (const m of text.matchAll(CLOZE)) set.add(Number(m[1]));
  return [...set].sort((a, b) => a - b);
}

export function cardOrds(card: Pick<Flashcard, "kind" | "front">): number[] {
  if (card.kind !== "cloze") return [1];
  const o = clozeOrds(card.front);
  return o.length ? o : [1];
}

// Splits cloze text into parts for rendering. The active cloze is hidden on the
// front and highlighted on the back; other clozes show their answers.
export type ClozePart = { text: string; kind: "plain" | "hidden" | "answer" | "other"; hint?: string };
export function clozeParts(text: string, ord: number, reveal: boolean): ClozePart[] {
  const out: ClozePart[] = [];
  let last = 0;
  for (const m of text.matchAll(CLOZE)) {
    if (m.index! > last) out.push({ text: text.slice(last, m.index), kind: "plain" });
    const n = Number(m[1]);
    if (n === ord) out.push(reveal ? { text: m[2], kind: "answer" } : { text: m[3] || "…", kind: "hidden", hint: m[3] });
    else out.push({ text: m[2], kind: "other" });
    last = m.index! + m[0].length;
  }
  if (last < text.length) out.push({ text: text.slice(last), kind: "plain" });
  return out;
}

// ---------- Figures (image occlusion) -------------------------------------

export type Region =
  | { id: string; label: string; shape: "rect"; x: number; y: number; w: number; h: number }
  | { id: string; label: string; shape: "ellipse"; cx: number; cy: number; rx: number; ry: number }
  | { id: string; label: string; shape: "poly"; points: string };
export type Figure = { id: string; title: string; credit: string; svg: string; regions: Region[]; targets: string[] };

export const FIGURES: Record<string, Figure> = { [larynxSuperiorView.id]: larynxSuperiorView };

function regionSvg(r: Region, attrs: string) {
  if (r.shape === "rect") return `<rect x="${r.x}" y="${r.y}" width="${r.w}" height="${r.h}" rx="6" ${attrs}/>`;
  if (r.shape === "ellipse") return `<ellipse cx="${r.cx}" cy="${r.cy}" rx="${r.rx}" ry="${r.ry}" ${attrs}/>`;
  return `<polygon points="${r.points}" stroke-linejoin="round" ${attrs}/>`;
}

// Hide all, guess one: every region is masked; the target mask is a different
// colour. On the back the target is uncovered and outlined; the rest stay hidden.
export function occlusionSvg(o: Occlusion, reveal: boolean): string {
  const fig = FIGURES[o.figure];
  if (!fig) return "";
  const masks = fig.regions
    .filter((r) => o.masks.includes(r.id))
    .map((r) => {
      if (r.id === o.target) {
        return reveal
          ? regionSvg(r, `fill="none" stroke="#f5b800" stroke-width="3"`)
          : regionSvg(r, `fill="#f5b800" stroke="#8a6500" stroke-width="2"`);
      }
      return regionSvg(r, `fill="#4a6fa5" stroke="#2c4870" stroke-width="2"`);
    })
    .join("");
  return fig.svg.replace("</svg>", `<g aria-hidden="true">${masks}</g></svg>`);
}

// ---------- Scheduler ------------------------------------------------------

export const RATINGS = [
  { value: 1, label: "Again", key: "1" },
  { value: 2, label: "Hard", key: "2" },
  { value: 3, label: "Good", key: "3" },
  { value: 4, label: "Easy", key: "4" },
] as const;

export function scheduler(retention = 0.9) {
  return fsrs(generatorParameters({ request_retention: retention, enable_fuzz: true, enable_short_term: true }));
}

export function toFsrs(s: CardState | null, now = new Date()): FsrsCard {
  if (!s) return createEmptyCard(now);
  return {
    due: new Date(s.due),
    stability: s.stability,
    difficulty: s.difficulty,
    elapsed_days: s.elapsed_days,
    scheduled_days: s.scheduled_days,
    learning_steps: s.learning_steps,
    reps: s.reps,
    lapses: s.lapses,
    state: s.state,
    last_review: s.last_review ? new Date(s.last_review) : undefined,
  } as FsrsCard;
}

export function intervalLabel(due: Date, now = new Date()): string {
  const mins = Math.max(1, Math.round((due.getTime() - now.getTime()) / 60000));
  if (mins < 60) return `${mins}m`;
  const hrs = Math.round(mins / 60);
  if (hrs < 24) return `${hrs}h`;
  const days = Math.round(hrs / 24);
  if (days < 31) return `${days}d`;
  const months = days / 30.4;
  if (months < 12) return `${months.toFixed(months < 3 ? 1 : 0)}mo`;
  return `${(days / 365).toFixed(1)}y`;
}

export function previewIntervals(s: CardState | null, retention = 0.9, now = new Date()): Record<number, string> {
  const f = scheduler(retention);
  const res = f.repeat(toFsrs(s, now), now);
  const out: Record<number, string> = {};
  for (const r of [1, 2, 3, 4] as Grade[]) out[r] = intervalLabel(res[r].card.due, now);
  return out;
}

export const STATE_LABEL = ["New", "Learning", "Review", "Relearning"];
