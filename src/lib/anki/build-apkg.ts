// Builds an Anki package (.apkg) from Otobrain flashcards, entirely in the
// browser (or Node for tests). Cloze cards become Anki cloze notes, basic cards
// become basic notes, and image-occlusion cards become basic notes whose front
// and back are SVG images (all regions hidden, the asked one highlighted),
// which works in every Anki version without add-ons.

import type { SqlJsStatic } from "sql.js";
import { zipSync, strToU8 } from "fflate";
import { APKG_COL, APKG_SCHEMA } from "./apkg-base";
import { cardOrds, occlusionSvg, type Flashcard } from "@/lib/flashcards";

export type ExportItem = {
  card: Flashcard;
  entry: { name: string; slug: string; subsite: string; section: string; path: string };
};

const BASIC_ID = 1734500000101;
const CLOZE_ID = 1734500000102;

const CSS = `.card{font-family:-apple-system,system-ui,Segoe UI,Roboto,sans-serif;font-size:20px;line-height:1.5;text-align:left;color:#17212b;background:#fff;max-width:720px;margin:0 auto;padding:12px}
.nightMode .card,.night_mode .card{color:#e3e7ea;background:#1d2328}
.cloze{font-weight:700;color:#0e6b6b}.nightMode .cloze{color:#5bbfb6}
.extra{margin-top:14px;font-size:16px;color:#5a6570}
.src{margin-top:14px;font-size:13px;color:#5a6570}
img{max-width:100%;height:auto}`;

function model(id: number, name: string, type: 0 | 1, fields: string[], tmpls: { name: string; qfmt: string; afmt: string }[], deckId: number) {
  return {
    id: String(id), name, type, mod: Math.floor(Date.now() / 1000), usn: -1, sortf: 0, did: deckId,
    tmpls: tmpls.map((t, ord) => ({ ...t, ord, did: null, bqfmt: "", bafmt: "", bfont: "", bsize: 0 })),
    flds: fields.map((n, ord) => ({ name: n, ord, sticky: false, rtl: false, font: "Arial", size: 20, media: [] })),
    css: CSS,
    latexPre: "\\documentclass[12pt]{article}\n\\special{papersize=3in,5in}\n\\usepackage[utf8]{inputenc}\n\\usepackage{amssymb,amsmath}\n\\pagestyle{empty}\n\\setlength{\\parindent}{0in}\n\\begin{document}\n",
    latexPost: "\\end{document}",
    latexsvg: false,
    req: type === 1 ? [[0, "any", [0]]] : [[0, "any", [0]]],
    tags: [], vers: [],
  };
}

// Stable 32-bit hash to make deck ids, note ids and guids repeatable across exports.
function hash(s: string) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
  return h >>> 0;
}
const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const tag = (s: string) => s.toLowerCase().replace(/[^a-z0-9_-]+/g, "-").replace(/^-|-$/g, "");

export function buildApkg(SQL: SqlJsStatic, items: ExportItem[], opts: { origin: string; rootDeck?: string }): Uint8Array {
  const db = new SQL.Database();
  db.exec(APKG_SCHEMA);
  db.exec(APKG_COL);

  const root = opts.rootDeck || "Otobrain";
  const now = Math.floor(Date.now() / 1000);
  const decks: Record<string, unknown> = JSON.parse(db.exec("select decks from col")[0].values[0][0] as string);
  const deckIdFor = new Map<string, number>();
  const ensureDeck = (name: string) => {
    if (deckIdFor.has(name)) return deckIdFor.get(name)!;
    // Create parents too, so the hierarchy shows in Anki.
    const parts = name.split("::");
    for (let i = 1; i <= parts.length; i++) {
      const n = parts.slice(0, i).join("::");
      if (deckIdFor.has(n)) continue;
      const id = 1500000000000 + hash("deck:" + n);
      deckIdFor.set(n, id);
      decks[String(id)] = {
        id, name: n, mod: now, usn: -1, collapsed: false, conf: 1, desc: i === 1 ? "Exported from Otobrain. Every card links back to its source-checked library entry." : "",
        dyn: 0, extendNew: 10, extendRev: 50, lrnToday: [0, 0], newToday: [0, 0], revToday: [0, 0], timeToday: [0, 0],
      };
    }
    return deckIdFor.get(name)!;
  };
  const firstDeck = ensureDeck(root);
  const models = {
    [BASIC_ID]: model(BASIC_ID, "Otobrain Basic", 0, ["Front", "Back", "Extra", "Source"], [
      { name: "Card 1", qfmt: "{{Front}}", afmt: "{{FrontSide}}<hr id=answer>{{Back}}{{#Extra}}<div class=extra>{{Extra}}</div>{{/Extra}}<div class=src>{{Source}}</div>" },
    ], firstDeck),
    [CLOZE_ID]: model(CLOZE_ID, "Otobrain Cloze", 1, ["Text", "Extra", "Source"], [
      { name: "Cloze", qfmt: "{{cloze:Text}}", afmt: "{{cloze:Text}}{{#Extra}}<div class=extra>{{Extra}}</div>{{/Extra}}<div class=src>{{Source}}</div>" },
    ], firstDeck),
  };

  const media: Record<string, string> = {};
  const files: Record<string, Uint8Array> = {};
  const addMedia = (name: string, body: string) => {
    if (Object.values(media).includes(name)) return;
    const idx = String(Object.keys(media).length);
    media[idx] = name;
    files[idx] = strToU8(body);
  };

  const insNote = db.prepare("insert into notes values (?,?,?,?,?,?,?,?,?,?,?)");
  const insCard = db.prepare("insert into cards values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)");
  let due = 1;
  for (const { card, entry } of items) {
    const deck = ensureDeck([root, entry.section, entry.subsite, entry.name].join("::"));
    const source = `<a href="${esc(opts.origin + entry.path)}">${esc(entry.name)}</a> (Otobrain, source-checked)`;
    const tags = ` otobrain ${tag(entry.section)} ${tag(entry.slug)} ${card.kind === "occlusion" ? "image-occlusion" : card.kind} `;
    const nid = 1600000000000 + card.id * 10;
    let mid: number, flds: string[];
    if (card.kind === "cloze") {
      mid = CLOZE_ID;
      flds = [esc(card.front), esc(card.extra), source];
    } else if (card.kind === "occlusion" && card.occlusion) {
      const base = `otobrain-${card.occlusion.figure}-${card.occlusion.target}`;
      addMedia(`${base}-q.svg`, occlusionSvg(card.occlusion, false));
      addMedia(`${base}-a.svg`, occlusionSvg(card.occlusion, true));
      mid = BASIC_ID;
      flds = [`${esc(card.front || "Name the highlighted structure.")}<br><img src="${base}-q.svg">`, `<img src="${base}-a.svg"><br><b>${esc(card.back)}</b>`, esc(card.extra), source];
    } else {
      mid = BASIC_ID;
      flds = [esc(card.front), esc(card.back), esc(card.extra), source];
    }
    const guid = "otb" + hash(card.key).toString(36) + hash(card.key + "#").toString(36);
    insNote.run([nid, guid, mid, now, -1, tags, flds.join("\x1f"), flds[0].replace(/<[^>]+>/g, ""), 0, 0, ""]);
    const ords = card.kind === "cloze" ? cardOrds(card) : [1];
    for (const o of ords) {
      insCard.run([nid + o, nid, deck, o - 1, now, -1, 0, 0, due++, 0, 0, 0, 0, 0, 0, 0, 0, ""]);
    }
  }
  insNote.free();
  insCard.free();
  db.run("update col set decks = ?, models = ?, mod = ?", [JSON.stringify(decks), JSON.stringify(models), Date.now()]);
  const bytes = db.export();
  db.close();
  return zipSync({ "collection.anki2": bytes, media: strToU8(JSON.stringify(media)), ...files });
}
