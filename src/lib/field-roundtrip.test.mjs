import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  fieldValueToText,
  parseLines,
  parseRich,
  richToText,
  textToFieldValue,
} from "./format.ts";
import { parseGuides, parsedGuideToRow, FIELD_ORDER } from "./guide-import.ts";
import { SECTIONS } from "./library.ts";

const RICH_LINES = [
  "- First steps: apply firm pressure for at least 5 minutes.",
  "- Find the site: look after clot removal.",
  "",
  "- Packing: use when bleeding continues.",
];

const GUIDE_MD = `# Anterior epistaxis
Subspecialty: Rhinology
Urgency: Urgent
Subsite: Nose & sinuses

## Abbreviations and keywords
### Abbreviations
- TXA: tranexamic acid

## Clinical considerations at a glance
- Most bleeds are anterior.

## Consult question
Where is the bleeding, and has first aid stopped it?

## Triage and red flags
- Airway compromise
- Ongoing brisk bleeding

## Focused history
- Side, duration, and estimated blood loss

## Focused exam
- Anterior rhinoscopy after clot removal

## Workup
- Check hemoglobin if bleeding is heavy

## Differential diagnosis
- Anterior vessel bleed
- Posterior bleed

## Initial management
- First steps: apply firm pressure for at least 5 minutes.
- Find the site: look after clot removal.
- Packing: use when bleeding continues.

## Definitive / escalation management
- ENT review if packing fails

## Linked procedures
- Nasal packing

## Disposition and follow-up
- Discharge with return precautions if bleeding has stopped

## When to call the attending
- Bleeding that continues after packing

## Pearls and pitfalls
- Do not pack both sides of the septum without a plan

## Key references
1. Example guideline. [Open paper](https://example.org/paper)

## Recommended equipment
- Headlight
- Nasal speculum
`;

function editorRoundTrip(type, value, rowKeys = []) {
  const text = fieldValueToText(type, value, rowKeys);
  return { text, saved: textToFieldValue(type, text, rowKeys) };
}

describe("rich text[] editor serialization", () => {
  it("joins rich lines with newlines rather than commas", () => {
    const text = fieldValueToText("rich", RICH_LINES);
    assert.equal(text, RICH_LINES.join("\n"));
    assert.equal(text.includes(",- "), false);
    assert.notEqual(text, String(RICH_LINES));
  });

  it("round-trips rich bullets through the editor without collapsing", () => {
    const { text, saved } = editorRoundTrip("rich", RICH_LINES);
    assert.equal(text.split("\n").length, RICH_LINES.length);
    assert.deepEqual(saved, RICH_LINES);
  });

  it("parses Windows and old Mac line endings the same as Unix", () => {
    const unix = RICH_LINES.join("\n");
    assert.deepEqual(parseRich(unix.replace(/\n/g, "\r\n")), RICH_LINES);
    assert.deepEqual(parseRich(unix.replace(/\n/g, "\r")), RICH_LINES);
    assert.deepEqual(textToFieldValue("rich", unix.replace(/\n/g, "\r\n")), RICH_LINES);
  });

  it("keeps lines fields separated on load and save", () => {
    const items = ["Headlight", "Nasal speculum"];
    const { text, saved } = editorRoundTrip("lines", items);
    assert.equal(text, "Headlight\nNasal speculum");
    assert.deepEqual(saved, items);
    assert.deepEqual(parseLines("Headlight\r\nNasal speculum"), items);
  });

  it("loads a string rich value as separate lines instead of leaving it unchanged", () => {
    assert.equal(richToText(RICH_LINES.join("\n")), RICH_LINES.join("\n"));
    assert.deepEqual(textToFieldValue("rich", richToText(RICH_LINES.join("\r\n"))), RICH_LINES);
  });
});

describe("library editor field round-trip", () => {
  const samples = {
    text: "Epistaxis",
    textarea: "Line one\nLine two",
    select: "Urgent",
    subsite: "3",
    date: "2026-12-28",
    lines: ["Headlight", "Nasal speculum"],
    rich: RICH_LINES,
    sections: [{ title: "Treatment", lines: ["Pack if needed"] }],
    blocks: [{ title: "Deep dive", body: "More detail" }],
    qa: [{ q: "Where?", a: "Anterior septum" }],
    rows: [{ name: "Study", year: "2020" }],
  };

  for (const sec of Object.values(SECTIONS)) {
    it(`preserves every ${sec.key} field through editor load and save`, () => {
      for (const field of sec.fields) {
        const sample = samples[field.type];
        assert.notEqual(sample, undefined, `missing sample for ${field.type}`);
        const rowKeys = field.rowKeys || (field.type === "rows" ? ["name", "year"] : []);
        const loaded = fieldValueToText(field.type, sample, rowKeys);
        if ((field.type === "rich" || field.type === "lines") && Array.isArray(sample) && sample.length > 1) {
          assert.notEqual(loaded, String(sample), `${field.name} must not comma-join`);
          assert.ok(loaded.includes("\n"), `${field.name} must keep line breaks`);
        }
        const saved = textToFieldValue(field.type, loaded, rowKeys);
        if (field.type === "subsite") assert.equal(saved, 3);
        else if (field.type === "sections") assert.deepEqual(saved, sample);
        else if (field.type === "blocks") assert.deepEqual(saved, sample);
        else if (field.type === "qa") assert.deepEqual(saved, sample);
        else if (field.type === "rows") assert.deepEqual(saved, sample);
        else if (field.type === "lines" || field.type === "rich") assert.deepEqual(saved, sample);
        else assert.equal(saved, sample);
      }
    });
  }
});

describe("consult guide importer round-trip", () => {
  it("stores rich and list fields as arrays of lines", () => {
    const [guide] = parseGuides(GUIDE_MD);
    assert.ok(guide);
    assert.equal(guide.warnings.filter((w) => w.startsWith("Missing:")).length, 0);
    const row = parsedGuideToRow(guide);

    for (const field of FIELD_ORDER) {
      const value = row[field.key];
      if (field.kind === "text") {
        assert.equal(typeof value, "string");
        continue;
      }
      assert.ok(Array.isArray(value), `${field.key} should stay an array`);
      assert.ok(value.length >= 1, `${field.key} should keep its lines`);
      if (value.length > 1) {
        assert.equal(value.some((line) => String(line).includes(",- ")), false);
      }
    }

    assert.deepEqual(row.initial_management, [
      "- First steps: apply firm pressure for at least 5 minutes.",
      "- Find the site: look after clot removal.",
      "- Packing: use when bleeding continues.",
    ]);
    assert.deepEqual(row.bring, ["Headlight", "Nasal speculum"]);
    assert.deepEqual(row.linked_procedures, ["Nasal packing"]);
  });

  it("round-trips an imported guide through the editor without collapsing", () => {
    const [guide] = parseGuides(GUIDE_MD.replace(/\n/g, "\r\n"));
    const row = parsedGuideToRow(guide);
    const sec = SECTIONS["consult-guides"];

    for (const field of sec.fields) {
      if (!(field.name in row)) continue;
      const loaded = fieldValueToText(field.type, row[field.name], field.rowKeys || []);
      const saved = textToFieldValue(field.type, loaded, field.rowKeys || []);
      if (field.type === "rich" || field.type === "lines") {
        assert.deepEqual(saved, row[field.name], field.name);
        if (Array.isArray(row[field.name]) && row[field.name].length > 1) {
          assert.ok(loaded.includes("\n"), `${field.name} editor text`);
          assert.notEqual(loaded, String(row[field.name]));
        }
      } else if (field.type === "textarea") {
        assert.equal(saved, row[field.name]);
      }
    }
  });

  it("keeps arrays when an update/merge writes the parsed guide again", () => {
    const [first] = parseGuides(GUIDE_MD);
    const created = parsedGuideToRow(first);
    const [again] = parseGuides(GUIDE_MD);
    const updated = parsedGuideToRow(again);
    assert.deepEqual(updated.initial_management, created.initial_management);
    assert.deepEqual(updated.red_flags, created.red_flags);
    assert.ok(Array.isArray(updated.initial_management));
    assert.equal(updated.initial_management.length, 3);
  });
});
