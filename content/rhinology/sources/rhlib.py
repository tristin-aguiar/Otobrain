"""Helpers to build rhinology entries. PubMed metadata comes from a local
cache (/tmp/pm/db.json, saved as pubmed_cache.json) filled from the PubMed connector; P() pulls authors,
title, journal, year and DOI from it so citations are not hand-typed."""
import json, re, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pubmed_cache.json')
DB = json.load(open('/tmp/pm/db.json')) if os.path.exists('/tmp/pm/db.json') else json.load(open(_CACHE)) if os.path.exists(_CACHE) else {}


def _authors(a):
    return ', '.join(a[:3]) + (', et al' if len(a) > 3 else '')


def P(key, pmid, design, level):
    r = DB[pmid]
    d = dict(key=key, pmid=pmid, authors=_authors(r['authors']), title=r['title'].rstrip('.'), journal=r['journal'], year=int(r['year']), design=design, level=level)
    if r.get('doi'):
        d['doi'] = r['doi']
    return d


def M(key, pmid, doi, authors, title, journal, year, design, level):
    d = dict(key=key, pmid=pmid, authors=authors, title=title, journal=journal, year=year, design=design, level=level)
    if doi:
        d['doi'] = doi
    return d


def U(key, url, authors, title, journal, year, design, level, doi=None):
    d = dict(key=key, url=url, authors=authors, title=title, journal=journal, year=year, design=design, level=level)
    if doi:
        d['doi'] = doi
    return d


def build(fname, slug, name, icd, definition, refs, keys, S, subsite=2, subspecialty='Rhinology', yld='high'):
    path = os.path.join(HERE, 'entries', fname)
    for r in refs:
        r.pop('key_article', None)
        if r['key'] in keys:
            r['key_article'] = True
    idx = {r['key']: i + 1 for i, r in enumerate(refs)}
    def c(*ks):
        return ''.join(f'[{idx[k]}]' for k in ks)
    secs = [dict(title=t, lines=[l(c) if callable(l) else l for l in L]) for t, L in S]
    e = dict(slug=slug, name=name, subsite=subsite, subspecialty=subspecialty, icd10=icd, board_yield=yld, definition=definition, refs=refs, sections=secs)
    json.dump(e, open(path, 'w'), indent=1, ensure_ascii=False)
    w = sum(len(re.sub(r'\[\d+\]', '', l).split()) for s in secs for l in s['lines'])
    used = set(int(n) for s in secs for l in s['lines'] for n in re.findall(r'\[(\d+)\]', l))
    nolab = [(s['title'], l[:40]) for s in secs for l in s['lines'] if not l.startswith('**')]
    print(fname, 'words', w, 'refs', len(refs), 'key', sum(1 for r in refs if r.get('key_article')), 'unused', sorted(set(range(1, len(refs) + 1)) - used), 'unlabeled', nolab, 'sections', len(secs))

# Refs already PubMed-checked in earlier entries (larynx v2, otology), reusable by key.
import glob as _g
_ROOT = os.path.dirname(HERE)
PRIOR = {}
for _f in _g.glob(os.path.join(_ROOT, 'larynx-pilot', 'v2', '*.json')) + _g.glob(os.path.join(_ROOT, 'otology', 'entries', '*.json')) + _g.glob(os.path.join(_ROOT, 'head-neck', 'entries', '*.json')):
    if _f.endswith('.check.json'):
        continue
    for _r in json.load(open(_f)).get('refs', []):
        PRIOR.setdefault(_r['key'], {k: v for k, v in _r.items() if k != 'key_article'})


def R(key, newkey=None):
    d = dict(PRIOR[key])
    if newkey:
        d['key'] = newkey
    return d
