#!/usr/bin/env python3
"""mesure_1294b.py TRANSCRIPTION CODES-PRIVES.tsv GRAINE NCTRL : part des mots (>= 4 lettres) à finale latine (PREREG-1294b)."""
import sys,random,re
FIN=("us","um","is","am","em","ae","nt","it","ur","os","as","es","ia")
codes=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8')]
val={c[0]:c[2].split(',')[0].strip().replace('v','u').replace('j','i') for c in codes}
toks=[]
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    l=re.sub(r'^L\d+\s+','',l.strip())
    for w in l.split(' / '):
        w=w.split()
        if len(w)>=4: toks.append(w)
def score(v):
    words=[''.join(v.get(s,'?') for s in w) for w in toks]
    return sum(x.endswith(FIN) for x in words)/len(words), words
s,words=score(val)
r=random.Random(int(sys.argv[3])); ks=list(val); cs=[]
for _ in range(int(sys.argv[4])):
    vs=[val[k] for k in ks]; r.shuffle(vs); cs.append(score(dict(zip(ks,vs)))[0])
cs.sort(); q95=cs[int(0.95*len(cs))-1]; n=len(words)
v='TABLE VALIDE SUR 1294' if n>=30 and s>=0.35 and s>=q95+0.15 else 'ECHEC' if s<q95+0.05 else 'INDETERMINE'
print(f'mots4={n} part={s:.4f} ctrl_q95={q95:.4f} ctrl_moy={sum(cs)/len(cs):.4f} ctrl_max={cs[-1]:.4f} ecart_q95={s-q95:+.4f} verdict={v}')
print(' '.join(words))
