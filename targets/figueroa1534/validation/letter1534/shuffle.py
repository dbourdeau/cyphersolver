"""python3 shuffle.py : 5,000 shuffled keys (values permuted among the non-null signs, seed 744) against key_own.tsv.
Score = share of decoded letters covered by words of 4 letters or more of lang/lexicons/es.json.gz (best tiling)."""
import contextlib, gzip, io, json, pathlib, random, unicodedata
with contextlib.redirect_stdout(io.StringIO()):
    from decode import A, K
R = pathlib.Path(__file__).resolve().parents[4]
W = json.load(gzip.open(R/'lang/lexicons/es.json.gz'))
W = {''.join(c for c in unicodedata.normalize('NFD', w) if c.isalpha()) for w in W}
W = {w for w in W if len(w) >= 4}
def score(t):
    b = [0]*(len(t)+1)
    for i in range(1, len(t)+1):
        b[i] = b[i-1]
        for L in range(4, min(16, i)+1):
            if t[i-L:i] in W: b[i] = max(b[i], b[i-L]+L)
    return b[-1]/len(t)
seq = [x for a in A for x in a]; sg = [k for k in K if K[k]]; v = [K[k] for k in sg]
r = score(''.join(K[x] for x in seq)); random.seed(744); S = []
for _ in range(5000):
    p = v[:]; random.shuffle(p); q = dict(zip(sg, p)); S.append(score(''.join(q.get(x, '') for x in seq)))
S.sort()
print(f'words {len(W)}; key {r:.3f}; shuffled: best {S[-1]:.3f}, p99 {S[4949]:.3f}, mean {sum(S)/5000:.3f}; shuffles >= key: {sum(s >= r for s in S)}/5000')
