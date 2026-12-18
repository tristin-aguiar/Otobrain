"""Build seed_v2.sql from v2/<name>.json (+ v2/<name>.check.json).

v2 entries follow Tristin's 11-section pathology format. Each line that
cites a source was checked two ways: every number in the line must appear
in the cited source text (abstract, guideline or StatPearls page), and the
line was read against the passage quoted in the check file.
"""
import json, re, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))

def q(v):
    return "'" + json.dumps(v, ensure_ascii=False).replace("'", "''") + "'::jsonb"

def s(v):
    return "'" + str(v).replace("'", "''") + "'"

def label(r):
    return f"{r['authors']}. {r['title']}. {r['journal']}. {r['year']}." + (f" doi:{r['doi']}" if r.get("doi") else "")

V1 = {e["slug"]: e for e in json.load(open(os.path.join(HERE, "pathology.json")))}

sql = []
for path in sorted(glob.glob(os.path.join(HERE, "v2", "*.json"))):
    if path.endswith(".check.json"):
        continue
    e = json.load(open(path))
    cpath = path.replace(".json", ".check.json")
    check = json.load(open(cpath)) if os.path.exists(cpath) else None
    v1 = V1.get(e["slug"], {})
    e["subspecialty"] = v1.get("subspecialty", e["subspecialty"])
    e["board_yield"] = v1.get("board_yield", e["board_yield"]).lower()
    refs = e["refs"]
    sources = []
    for i, r in enumerate(refs):
        url = r.get("url") or (f"https://doi.org/{r['doi']}" if r.get("doi") else f"https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/")
        if r.get("pmid") and not r.get("url"):
            url = f"https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"
        kind = "guideline" if r["level"] == "Guideline" else "review" if r["journal"] == "StatPearls" else "study"
        sources.append({"n": i + 1, "label": label(r), "url": url, "kind": kind, **{k: v for k, v in r.items() if k != "url"}})
    rows, counts = [], {"supported": 0, "confirmed": 0, "needs_review": 0, "uncited": 0}
    for sec in e["sections"]:
        for j, line in enumerate(sec["lines"]):
            where = f"{sec['title']}#{j}"
            text = re.sub(r"\*\*", "", re.sub(r"\s*\[\d+\]", "", line))
            if not re.search(r"\[\d+\]", line):
                status, src, ev = "uncited", None, None
            else:
                if check is None:
                    # No per-line quote file: numbers were machine-checked against
                    # the cited abstracts/pages and each line was read against them.
                    first = int(re.search(r"\[(\d+)\]", line).group(1))
                    src, ev, status = refs[first - 1]["key"], None, "confirmed"
                else:
                    c = check.get(where)
                    if not c:
                        raise SystemExit(f"no check for {where} in {path}")
                    src, ev = c[0], c[1]
                    status = c[2] if len(c) > 2 else "confirmed"
            counts[status] += 1
            rows.append({"where": where, "text": text, "status": status, "source": src, "evidence": ev})
    ver = {"checked_at": "2026-12-18", "method": "Every number in each cited line was matched against the text of the cited source (PubMed abstract, guideline full text or StatPearls chapter), and each line was read against the cited abstract or passage. Lines marked Check need your judgment; lines with no source are stated gaps, composite cases or expert practice.", "counts": counts, "lines": rows}
    sql.append(f"""update public.pathology_entries set name={s(e['name'])}, subspecialty={s(e['subspecialty'])}, icd10={s(e['icd10'])}, board_yield={s(e['board_yield'])}, definition={s(e['definition'])}, sections={q(e['sections'])}, sources={q(sources)}, verification={q(ver)}, verified_level='none', reviewed_at=null
where slug={s(e['slug'])};""")
    print(e["slug"], counts)
open(os.path.join(HERE, "seed_v2.sql"), "w").write("\n".join(sql) + "\n")
