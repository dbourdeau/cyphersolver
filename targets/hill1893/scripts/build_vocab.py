"""Construit l'index Slater (n° -> mot) à partir des OCR archive.org (1890 LoC + 1888 Toronto, mêmes planches)."""
import re, sys, json, collections
src = sys.argv[1:-1]; out = sys.argv[-1]
FIX = str.maketrans({'S':'8','$':'9','O':'0','o':'0','I':'1','l':'1','B':'8','Z':'2','z':'2','g':'9','G':'6','b':'6'})
cand = collections.defaultdict(collections.Counter)
for f in src:
    toks = re.split(r'\s+', open(f, encoding='utf-8', errors='replace').read())
    last_word = None; dist = 99
    for t in toks:
        tt = t.strip('.,;:|\'"`•*-_!')
        if not tt: continue
        if re.fullmatch(r'[0-9SOoIl$BZ]{5}', tt) and sum(c.isdigit() for c in tt) >= 3:
            n = int(tt.translate(FIX))
            if last_word and dist <= 3 and n < 25000:
                cand[n][last_word] += 1
            last_word = None; dist = 99
        elif re.fullmatch(r"[A-Za-z][a-z\-']+", tt) and len(tt) >= 2:
            last_word = tt.lower(); dist = 0
        else:
            dist += 1
best = {}
for n, c in cand.items():
    best[n] = c.most_common(1)[0][0]
# contrôle de monotonie : garder les entrées alphabétiquement cohérentes avec voisins
ks = sorted(best)
ok = {}
for i, n in enumerate(ks):
    w = best[n]
    prev = [best[k] for k in ks[max(0,i-3):i]]
    nxt = [best[k] for k in ks[i+1:i+4]]
    good = sum(p <= w for p in prev) + sum(w <= q for q in nxt)
    if good >= max(1, (len(prev)+len(nxt)) - 2):
        ok[n] = w
json.dump({str(k): ok[k] for k in sorted(ok)}, open(out, 'w'), indent=0)
print(len(cand), len(ok))
