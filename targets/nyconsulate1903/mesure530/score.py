# Mesure unique pré-enregistrée (PREREG.md). Usage : python3 -I score.py reference_R.tsv lookup.tsv
import sys, random, unicodedata
def norm(s):
    s = s.lower().replace('ѣ','е').replace('і','и').replace('ѳ','ф').replace('ё','е')
    return ''.join(c for c in s if 'а' <= c <= 'я')
ref = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#') and not l.startswith('g\t')]
look = {}
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#') or not l.strip() or l.startswith('code\t'): continue
    p = l.rstrip('\n').split('\t'); look[p[0]] = p[2] if len(p) > 2 else ''
vals = [norm(look.get(c, '')) for _, c, _ in ref]
pref = [norm(p) for _, _, p in ref]
def score(vs): return sum(1 for v, p in zip(vs, pref) if v and v.startswith(p)) / len(pref)
s = score(vals)
rng = random.Random(20261204); best = 0.0; ws = []
n = len(vals)
for _ in range(200):
    while True:
        idx = list(range(n)); rng.shuffle(idx)
        if all(i != j for i, j in enumerate(idx)): break
    w = score([vals[j] for j in idx]); ws.append(w); best = max(best, w)
for (g, c, p), v in zip(ref, vals): print(g, c, p, v, 'OK' if v and v.startswith(norm(p)) else 'NON', sep='\t')
print(f'score={s:.3f} n={len(pref)} meilleur_temoin={best:.3f} moyenne_temoins={sum(ws)/len(ws):.3f}')
print('VERDICT', 'PASSE' if (s >= 0.85 and s >= best + 0.30) else 'ECHEC')
