import json,re,glob
R={}
for f in glob.glob('/home/user/otobrain/content/larynx-pilot/v2/*.json')+glob.glob('/home/user/otobrain/content/otology/entries/*.json'):
    for r in json.load(open(f)).get('refs',[]): R.setdefault(r['key'],{k:v for k,v in r.items() if k!='key_article'})
def P(key,pmid,doi,authors,title,journal,year,design,level):
    return dict(key=key,pmid=pmid,doi=doi,authors=authors,title=title,journal=journal,year=year,design=design,level=level)
def SP(key,nbk,authors,title,year):
    return dict(key=key,url=f'https://www.ncbi.nlm.nih.gov/books/{nbk}/',authors=authors,title=title,journal='StatPearls',year=year,design='Narrative review',level='5')
def U(key,url,authors,title,journal,year,design,level,doi=None):
    d=dict(key=key,url=url,authors=authors,title=title,journal=journal,year=year,design=design,level=level)
    if doi: d['doi']=doi
    return d
def build(fname,slug,name,icd,definition,refs,keys,S,subspecialty='Otology',yld='high'):
    path='/home/user/otobrain/content/otology/entries/'+fname
    for r in refs:
        r.pop('key_article',None)
        if r['key'] in keys: r['key_article']=True
    idx={r['key']:i+1 for i,r in enumerate(refs)}
    def c(*ks): return ''.join(f'[{idx[k]}]' for k in ks)
    secs=[dict(title=t,lines=[l(c) if callable(l) else l for l in L]) for t,L in S]
    e=dict(slug=slug,name=name,subspecialty=subspecialty,icd10=icd,board_yield=yld,definition=definition,refs=refs,sections=secs)
    json.dump(e,open(path,'w'),indent=1,ensure_ascii=False)
    w=sum(len(re.sub(r'\[\d+\]','',l).split()) for s in secs for l in s['lines'])
    used=set(int(n) for s in secs for l in s['lines'] for n in re.findall(r'\[(\d+)\]',l))
    nolab=[(s['title'],l[:40]) for s in secs for l in s['lines'] if not l.startswith('**')]
    print(path,'words',w,'refs',len(refs),'key',sum(1 for r in refs if r.get('key_article')),'unused',sorted(set(range(1,len(refs)+1))-used),'unlabeled',nolab)
