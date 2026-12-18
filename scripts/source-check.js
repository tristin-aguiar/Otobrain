// Source check for library drafts.
// Scores every cited line of a content file against the text of the sources it cites,
// and returns the closest supporting passage. Run in a browser tab where the source
// texts are loaded into window.__src (NCBI and publisher pages block server-side fetches).
// A low score does not mean a line is wrong; it means a person must confirm it by hand.
window.__check = (claims) => {
  const stop = new Set("with that this from into than then when also have been were which their there these those most more less over under such about after before other usually often both only each between because while without within where very some many much does what them they will being".split(" "));
  const tok = (s) => (s.toLowerCase().match(/[a-z0-9.%]+/g) || [])
    .map((w) => w.replace(/[.]+$/, ""))
    .filter((w) => /\d/.test(w) || (w.length >= 4 && !stop.has(w)))
    .map((w) => (/\d/.test(w) ? w : w.slice(0, 6)));
  const cache = {};
  const windows = (k) => {
    if (cache[k]) return cache[k];
    const s = (window.__src[k] || "").split(/(?<=[.!?])\s+(?=[A-Z])/);
    return (cache[k] = s.map((x, i) => { const w = x + " " + (s[i + 1] || ""); return [w, new Set(tok(w))]; }));
  };
  return claims.map((c) => {
    const kw = [...new Set(tok(c.t))];
    let best = [0, "", ""];
    for (const k of c.k) {
      if (!window.__src[k]) { best[2] += " MISSING:" + k; continue; }
      for (const [x, set] of windows(k)) {
        let m = 0, tot = 0;
        for (const w of kw) { const wt = /\d/.test(w) ? 2 : 1; tot += wt; if (set.has(w)) m += wt; }
        const sc = tot ? m / tot : 0;
        if (sc > best[0]) best = [sc, x.slice(0, 260), k];
      }
    }
    return { id: c.id, s: Math.round(best[0] * 100), src: best[2], ev: best[1] };
  });
};
// Turn a content file into claims: one per cited line, with the source keys it cites.
window.__claims = (entries, fields) => {
  const out = [];
  for (const e of entries) {
    const add = (where, line) => {
      const ns = [...line.matchAll(/\[(\d+)\]/g)].map((m) => +m[1]);
      if (ns.length) out.push({ id: e.slug + "|" + where, t: line.replace(/\s*\[\d+\]/g, ""), k: ns.map((n) => e.sources[n - 1]) });
    };
    (e.sections || []).forEach((s, i) => s.lines.forEach((l, j) => add(s.title + "#" + j, l)));
    for (const f of fields || []) {
      const v = e[f];
      if (typeof v === "string") add(f, v);
      else if (Array.isArray(v)) v.forEach((x, j) => typeof x === "string" ? add(f + "#" + j, x) : x && add(f + "#" + j, Object.values(x).join(" ")));
    }
  }
  return out;
};
