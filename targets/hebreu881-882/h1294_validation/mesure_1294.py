#!/usr/bin/env python3
"""mesure_1294.py TRANSCRIPTION CODES-PRIVES.tsv GRAINE NCTRL : part des mots latins de la liste (PREREG-1294)."""
import sys,random,re
LISTE=set("et in ad de per cum est non qui quae que quod ex sed ut siue uel liber libri libro lib eius eiusdem a ab e si hoc item id sunt esse nec aut pro contra super sine ac atque etiam omnia dei deus".split())
codes=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8')]
val={c[0]:c[2].split(',')[0].strip().replace('v','u').replace('j','i') for c in codes}
toks=[]
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    l=re.sub(r'^L\d+\s+','',l.strip())
    for w in l.split(' / '):
        w=w.strip()
        if w and not w.startswith('['): toks.append(w.split())
def score(v):
    words=[''.join(v.get(s,'?') for s in w) for w in toks]
    return sum(x in LISTE for x in words)/len(words), words
s,words=score(val)
r=random.Random(int(sys.argv[3])); ks=list(val); best=0; tot=0
for _ in range(int(sys.argv[4])):
    vs=[val[k] for k in ks]; r.shuffle(vs); c,_w=score(dict(zip(ks,vs))); best=max(best,c); tot+=c
n=len(words); m=tot/int(sys.argv[4])
v='TABLE VALIDE SUR 1294' if n>=40 and s>=0.20 and s>=best+0.10 else 'ECHEC' if s<best+0.03 else 'INDETERMINE'
print(f'mots={n} part={s:.4f} ctrl_max={best:.4f} ctrl_moy={m:.4f} ecart={s-best:+.4f} verdict={v}')
print(' '.join(words))
