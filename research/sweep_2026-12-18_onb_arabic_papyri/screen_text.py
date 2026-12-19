import json, re, sys, collections
R = [json.loads(l) for l in open('raw/ap.jsonl', encoding='utf8')]
def txt(r, tags=('245','300','340','500','520','546','650')):
    return ' '.join(v for t in tags for f in r.get(t, []) for v in f.values())
def shelf(r):
    for f in r.get('AVA', []):
        if 'd' in f: return f['d']
    m = re.search(r'\((P\.Vindob\.[^)]*)\)', txt(r, ('245',)))
    return m.group(1) if m else ''
def digi(r):
    return [f.get('u') for f in r.get('856', []) if 'data.onb.ac.at/dtl' in f.get('u','') or 'PAP_' in f.get('u','')]
pap = [r for r in R if 'A. P.' in shelf(r) or 'A. Ch.' in shelf(r) or 'P.Vindob' in txt(r,('245',)) or any(f.get('a','').startswith('Papyrus') for f in r.get('340',[]))]
ara = [r for r in pap if any(f.get('a')=='ara' for f in r.get('041',[])) or 'A. P.' in shelf(r)]
print('records', len(R), 'papyrus-ish', len(pap), 'arabic', len(ara), 'with DTL image', sum(1 for r in ara if any('dtl' in u for u in digi(r))))
pat = re.compile(r'(Geheim|Chiffr|Krypt|unbekannt\w* (Schrift|Zeichen)|Zeichen|Symbol|Siglen|Kritzel|Federprob|Schreibübung|Alphabet|Buchstabenfolge|Buchstabenreihe|Zahlenreihe|magisch|Amulett|Zauber|rätsel|unverständlich|unklar|nicht arabisch|unidentif|koptische Zahl|Ziffer|Abǧad|abjad|Talisman)', re.I)
c = collections.Counter(); hits = []
for r in ara:
    t = txt(r)
    m = pat.findall(t)
    if m:
        for x in m: c[x[0].lower()] += 1
        hits.append(r)
print(c.most_common(40))
json.dump([{'id': r['id'], 'shelf': shelf(r), 'date': ' '.join(f.get('c','') for f in r.get('264',[])), 'img': digi(r), 'txt': txt(r)[:700]} for r in hits], open('raw/text_hits.json','w',encoding='utf8'), ensure_ascii=False, indent=0)
print('hits', len(hits))
