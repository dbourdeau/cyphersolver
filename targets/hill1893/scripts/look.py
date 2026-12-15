"""look.py vocab.json OFFSET mot... : n° du mot de code (exact ou encadrement), n−OFFSET et voisinage ±3."""
import json, sys, os, bisect
v = {int(k): w for k, w in json.load(open(sys.argv[1])).items()}
pp = next((q for q in (os.path.join(os.path.dirname(sys.argv[1]) or '.', n) for n in ('slater1890_patch.json', 'vocab_patch.json')) if os.path.exists(q)), '')
if os.path.exists(pp): v.update({int(k): w for k, w in json.load(open(pp)).items()})
off = int(sys.argv[2]); r = {}
for n, w in sorted(v.items()): r.setdefault(w, n)
al = sorted(r)
for w in sys.argv[3:]:
    w = w.lower()
    if w in r: n = r[w]; tag = ''
    else:
        i = bisect.bisect_left(al, w); lo = r[al[i-1]]; hi = r[al[i]]
        n = lo + 1; tag = f'(absent; entre {al[i-1]}={lo} et {al[i]}={hi})'
    p = (n - off) % 25000
    print(w, n, tag, '->', p, ' | '.join(f"{k}:{v.get(k,'·')}" for k in range(p-3, p+4)))
