// Generated from content/larynx-pilot/figures. Original schematic drawn for Otobrain.
import type { Figure } from "@/lib/flashcards";

export const larynxSuperiorView: Figure = {
  "id": "larynx-superior-view",
  "title": "Larynx, superior (laryngoscopic) view",
  "credit": "Original schematic drawn for Otobrain. Anterior (epiglottis) at top.",
  "regions": [
    {
      "id": "epiglottis",
      "label": "Epiglottis",
      "shape": "rect",
      "x": 104,
      "y": 74,
      "w": 192,
      "h": 44
    },
    {
      "id": "true-vocal-fold",
      "label": "True vocal fold",
      "shape": "poly",
      "points": "178,146 199,151 180,296 166,298 168,220"
    },
    {
      "id": "false-vocal-fold",
      "label": "False vocal fold (ventricular fold)",
      "shape": "poly",
      "points": "224,146 260,140 255,215 232,300 216,296 233,220"
    },
    {
      "id": "aryepiglottic-fold",
      "label": "Aryepiglottic fold",
      "shape": "poly",
      "points": "112,128 138,132 133,200 148,265 166,302 150,318 118,250 106,190"
    },
    {
      "id": "piriform-sinus",
      "label": "Piriform sinus",
      "shape": "poly",
      "points": "288,160 330,150 342,230 300,335 286,290"
    },
    {
      "id": "arytenoid",
      "label": "Arytenoid (corniculate and cuneiform prominences)",
      "shape": "ellipse",
      "cx": 234,
      "cy": 318,
      "rx": 24,
      "ry": 19
    }
  ],
  "targets": [
    "epiglottis",
    "true-vocal-fold",
    "false-vocal-fold",
    "aryepiglottic-fold",
    "piriform-sinus"
  ],
  "svg": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 400 400\" font-family=\"system-ui, sans-serif\">\n  <defs>\n    <radialGradient id=\"bg\" cx=\"50%\" cy=\"50%\" r=\"60%\"><stop offset=\"0\" stop-color=\"#7a2f35\"/><stop offset=\"1\" stop-color=\"#3b1418\"/></radialGradient>\n    <linearGradient id=\"muc\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#e79aa0\"/><stop offset=\"1\" stop-color=\"#c9666f\"/></linearGradient>\n    <linearGradient id=\"tvf\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"#f6efe9\"/><stop offset=\"1\" stop-color=\"#e4d6cc\"/></linearGradient>\n  </defs>\n  <rect width=\"400\" height=\"400\" rx=\"200\" fill=\"url(#bg)\"/>\n  <!-- piriform sinuses (dark recesses lateral to the aryepiglottic folds) -->\n  <path d=\"M70 150 C55 210 60 290 100 335 C115 300 118 230 112 160 Z\" fill=\"#2a0c10\"/>\n  <path d=\"M330 150 C345 210 340 290 300 335 C285 300 282 230 288 160 Z\" fill=\"#2a0c10\"/>\n  <!-- laryngeal inlet wall: aryepiglottic folds -->\n  <path d=\"M112 128 C100 190 112 260 150 318 L166 310 C140 255 132 190 138 132 Z\" fill=\"url(#muc)\" stroke=\"#a94c55\" stroke-width=\"1.5\"/>\n  <path d=\"M288 128 C300 190 288 260 250 318 L234 310 C260 255 268 190 262 132 Z\" fill=\"url(#muc)\" stroke=\"#a94c55\" stroke-width=\"1.5\"/>\n  <!-- false vocal folds (ventricular folds) -->\n  <path d=\"M140 140 C138 200 148 260 168 300 L184 296 C170 255 162 200 176 146 Z\" fill=\"#d9808a\" stroke=\"#b25c66\" stroke-width=\"1.2\"/>\n  <path d=\"M260 140 C262 200 252 260 232 300 L216 296 C230 255 238 200 224 146 Z\" fill=\"#d9808a\" stroke=\"#b25c66\" stroke-width=\"1.2\"/>\n  <!-- glottis (airway) with tracheal rings -->\n  <path d=\"M200 152 L176 294 L224 294 Z\" fill=\"#1c0709\"/>\n  <path d=\"M190 230 Q200 236 210 230 M185 255 Q200 263 215 255 M181 278 Q200 287 219 278\" stroke=\"#5a2228\" stroke-width=\"2\" fill=\"none\"/>\n  <!-- true vocal folds -->\n  <path d=\"M199 151 L178 146 C170 200 166 255 168 298 L178 296 C182 250 190 200 199 151 Z\" fill=\"url(#tvf)\" stroke=\"#cdbdb1\" stroke-width=\"1\"/>\n  <path d=\"M201 151 L222 146 C230 200 234 255 232 298 L222 296 C218 250 210 200 201 151 Z\" fill=\"url(#tvf)\" stroke=\"#cdbdb1\" stroke-width=\"1\"/>\n  <!-- arytenoid mounds (corniculate and cuneiform prominences) -->\n  <ellipse cx=\"166\" cy=\"318\" rx=\"22\" ry=\"17\" fill=\"#e08c95\" stroke=\"#a94c55\" stroke-width=\"1.5\"/>\n  <ellipse cx=\"234\" cy=\"318\" rx=\"22\" ry=\"17\" fill=\"#e08c95\" stroke=\"#a94c55\" stroke-width=\"1.5\"/>\n  <path d=\"M188 318 Q200 330 212 318\" stroke=\"#a94c55\" stroke-width=\"2\" fill=\"none\"/>\n  <!-- epiglottis -->\n  <path d=\"M104 132 C120 70 280 70 296 132 C270 108 130 108 104 132 Z\" fill=\"#f0b3b8\" stroke=\"#b25c66\" stroke-width=\"1.5\"/>\n  <path d=\"M150 110 Q200 96 250 110\" stroke=\"#d98a93\" stroke-width=\"2\" fill=\"none\"/>\n  <text x=\"200\" y=\"380\" font-size=\"11\" fill=\"#f3d9db\" opacity=\"0.85\" text-anchor=\"middle\">Schematic superior view, anterior at top. Not to scale.</text>\n</svg>\n"
};
