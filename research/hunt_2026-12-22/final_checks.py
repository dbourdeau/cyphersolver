"""Coordinator's own duplicate search over every ready record (22 Dec 2026): shelfmark, links, frames, and quoted cipher groups against
catalogue.json, research/leads.json, the stored DECODE dumps and the other lanes. Usage: python research/hunt_2026-12-22/final_checks.py"""
import json, glob, re, os, collections
H='research/hunt_2026-12-22/'
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',str(s or '').lower()).strip()
cat=json.load(open('catalogue.json',encoding='utf-8'))['entries']; leads=json.load(open('research/leads.json',encoding='utf-8'))['leads']
recs=[]
for f in sorted(glob.glob(H+'*/ready.json')):
    for e in json.load(open(f,encoding='utf-8')): recs.append((os.path.basename(os.path.dirname(f)),e))
def cipher(e):
    s=(e.get('vetting') or {}).get('seen') or {}
    return ' '.join(str(x) for x in (s.get('cipher'),e.get('folio_note'),e.get('status'),e.get('ciphertext')) if x)
def pairs(t):
    w=re.findall(r'[^\W_]+',t.lower()); g=[x if (re.fullmatch(r'\d{4,6}',x) and not re.fullmatch(r'1[4-9]\d\d',x)) or re.fullmatch(r'[a-zßäöü]{4,5}',x) and not x.isdigit() else None for x in w]
    return {(a,b) for a,b in zip(g,g[1:]) if a and b and (a.isdigit() or b.isdigit())}
def links(e): return {l['href'].rstrip('/') for l in (e.get('links') or []) if l.get('href')}
PDF=re.compile(r'(I_301_8_\d+_\d+)\.pdf')
def pages(e):
    f={m for l in links(e) for m in PDF.findall(l)}
    t=' '.join(str(e.get(k) or '') for k in('shelfmark','folio_note'))+' '+' '.join(str(l.get('label'))+' '+str(l.get('href')) for l in e.get('links') or [])
    n={int(x) for m in re.findall(r'(?:pp?\.|pages?|page=|PDF p\w*\.?)\s*(\d+(?:\s*(?:-|–|,|and)\s*\d+)*)',t) for x in re.findall(r'\d+',m)}
    return {(a,b) for a in f for b in n} if len(f)==1 else set()
old=[('cat',e) for e in cat]+[('lead',e) for e in leads]
Q=collections.defaultdict(list); S=collections.defaultdict(list); L=collections.defaultdict(list); P=collections.defaultdict(list)
for k,e in old:
    t=f"{k} {e['id']}"
    if len(norm(e.get('shelfmark')))>5: S[norm(e['shelfmark'])].append(t)
    for l in links(e): L[l].append(t)
    for p in pairs(cipher(e)): P[p].append(t)
    for q in pages(e): Q[q].append(t)
dec=collections.defaultdict(set)
D=[f for f in glob.glob('research/catalogue_harvest/decode/**/*',recursive=True) if f.endswith(('.json','.jsonl')) and os.path.getsize(f)<4e8]
allp=collections.defaultdict(list); hits=0
for n,(lane,e) in enumerate(recs):
    for p in pairs(cipher(e)): allp[p].append(n)
for f in D:
    for line in open(f,encoding='utf-8',errors='ignore'):
        if len(line)<4e6 or True:
            for p in pairs(line):
                if p in allp: dec[p].add(os.path.basename(f))
seenS=collections.defaultdict(list)
for n,(lane,e) in enumerate(recs):
    out=[]
    out+=['shelf '+x for x in S.get(norm(e.get('shelfmark')),[])]
    out+=['link '+x+' '+l[-45:] for l in links(e) for x in L.get(l,[]) if len(L[l])<4]
    out+=[f'page {q[0]} p. {q[1]}: '+', '.join(Q[q]) for q in sorted(pages(e)) if q in Q]
    c=collections.Counter(x for p in pairs(cipher(e)) for x in set(P.get(p,[])))
    out+=[f'pairs {v} {x}' for x,v in c.most_common(4)]
    c=collections.Counter(m for p in pairs(cipher(e)) for m in set(allp[p]) if m>n)
    out+=[f'pairs {v} with {recs[m][0]}: {recs[m][1]["title"][:50]}' for m,v in c.most_common(3)]
    out+=[f'decode {p} {dec[p]}' for p in pairs(cipher(e)) if p in dec][:3]
    if out: hits+=1; print(f'{lane} | {e["title"][:80]}\n    '+'\n    '.join(out))
print(len(recs),'records;',hits,'with something to look at;',len(D),'DECODE files;',len(allp),'pairs')
