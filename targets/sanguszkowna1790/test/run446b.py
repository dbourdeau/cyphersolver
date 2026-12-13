"""ROUND 2 (PLAN_446_AMENDMENT1.md): D is D3 (words of >=3 signs, corpus words seen >=5 times). Runs the registered solve (test/PLAN_446_SOLVE.md): plants, real text, shuffled controls, held-out P1->P3.
Usage: python3 test/run446.py plants|real|controls|heldout"""
import os, sys, json, random, time, gzip
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from common446 import load_joined, corpus_text, wordlist, norm_pl, BASE, REPO
from solve446 import build_table, decode, Problem, ALPHA
from solve446b import solve2 as _s2
def solve(W, n, lp, restarts=200, steps=20000, seed=0, freq=None):
    return _s2(W, n, lp, restarts=restarts, steps=30000, seed=seed)
OUT = os.path.join(BASE, 'test', 'results')
lp = build_table()
pl = wordlist(2)
try:
    fr = json.load(gzip.open(os.path.join(REPO, 'lang', 'lexicons', 'fr.json.gz'), 'rt', encoding='utf-8'))
    fr = {norm_pl(w).strip() for w in (fr if isinstance(fr, list) else fr.keys())}
except Exception:
    fr = set()
from collections import Counter
_wc = Counter(corpus_text().split())
LEX5 = {w for w, k in _wc.items() if k >= 5}
def D(decoded):
    ws = [w for w in decoded if len(w) >= 3]
    return sum(w in LEX5 for w in ws) / max(1, len(ws))

def encode(words):
    syms = sorted({s for w in words for s in w}); ids = {s: i for i, s in enumerate(syms)}
    return syms, [[ids[s] for s in w] for w in words]

real = [w for _, w in load_joined()]
mode = sys.argv[1]
if mode == 'plants':
    text = corpus_text().split(); res = []
    for k, seed in enumerate([11, 22, 33]):
        rng = random.Random(seed); st = rng.randrange(100000, len(text) - 1000)
        pw = text[st:st + len(real)]
        letters = sorted(set(''.join(pw)))
        signs = list(range(len(letters) + 2)); rng.shuffle(signs)
        key = {c: [signs[i]] for i, c in enumerate(letters)}
        key['e'].append(signs[-1]); key['a'].append(signs[-2])
        W = [[rng.choice(key[c]) for c in w] for w in pw]
        t = time.time(); r = solve(W, len(signs), lp, restarts=200, steps=20000, seed=seed)
        dec = decode(W, r[0][1]); ok = sum(a == b for x, y in zip(dec, pw) for a, b in zip(x, y)); tot = sum(map(len, pw))
        res.append({'seed': seed, 'letters_correct': ok / tot, 'D': D(dec), 'secs': time.time() - t, 'sample': ' '.join(dec[:15]), 'truth': ' '.join(pw[:15])})
        print(res[-1], flush=True)
    json.dump(res, open(os.path.join(OUT, 'RESULT2_plants.json'), 'w'), indent=1)
elif mode == 'real':
    syms, W = encode(real)
    r = solve(W, len(syms), lp, restarts=200, steps=20000, seed=446)
    best = r[0]; dec = decode(W, best[1])
    out = {'score': best[0], 'key': {s: ALPHA[best[1][i]] for i, s in enumerate(syms)}, 'D': D(dec),
           'top5_scores': [x[0] for x in r[:5]],
           'top5_keys_agree_with_best': [sum(a == b for a, b in zip(x[1], best[1])) / len(syms) for x in r[:5]],
           'decode': ' '.join(dec)}
    json.dump(out, open(os.path.join(OUT, 'RESULT2_real.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
elif mode == 'controls':
    rng = random.Random(4460); res = []
    toks = [s for w in real for s in w]
    for c in range(20):
        rng.shuffle(toks); it = iter(toks); sh = [[next(it) for _ in w] for w in real]
        syms, W = encode(sh); r = solve(W, len(syms), lp, restarts=50, steps=20000, seed=1000 + c)
        dec = decode(W, r[0][1]); res.append({'control': c, 'score': r[0][0], 'D': D(dec), 'sample': ' '.join(dec[:12])})
        print(res[-1], flush=True)
    json.dump(res, open(os.path.join(OUT, 'RESULT2_controls.json'), 'w'), indent=1)
elif mode == 'heldout':
    allw = load_joined(); p1 = [w for l, w in allw if l.startswith('P1')]; p3 = [w for l, w in allw if l.startswith('P3')]
    syms = sorted({s for w in p1 for s in w}); ids = {s: i for i, s in enumerate(syms)}
    W1 = [[ids[s] for s in w] for w in p1]
    r = solve(W1, len(syms), lp, restarts=200, steps=20000, seed=4461); key = r[0][1]
    def dec3(k):
        return [''.join(ALPHA[k[ids[s]]] if s in ids else '?' for s in w) for w in p3]
    d3 = D(dec3(key)); rng = random.Random(4462); ctrl = []
    for _ in range(1000):
        k = list(key); rng.shuffle(k); ctrl.append(D(dec3(k)))
    out = {'p1_words': len(p1), 'p3_words': len(p3), 'p3_signs_unseen_in_p1': sorted({s for w in p3 for s in w} - set(syms)),
           'key_p1': {s: ALPHA[key[i]] for i, s in enumerate(syms)}, 'D_p1': D(decode(W1, key)), 'D_p3': d3,
           'control_max': max(ctrl), 'control_mean': sum(ctrl) / len(ctrl),
           'pass': d3 >= 0.5 and d3 >= max(ctrl) + 0.2, 'p3_decode': ' '.join(dec3(key))}
    json.dump(out, open(os.path.join(OUT, 'RESULT2_heldout.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
