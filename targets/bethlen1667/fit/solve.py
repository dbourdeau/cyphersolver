#!/usr/bin/env python3
"""Simulated-annealing key search for the 2238 numbers under the Bethlen 5-gram model.
Fits on the FIT lines only and prints only their plaintext; the held-out lines are not decoded here.
Usage: solve.py [--inj] [--restarts R] [--iters N] [--seed S] [--tokens FILE] [--fitlines P1,P2,...] [--out key.json]
--inj: one letter per number (monoalphabetic). Default: homophones allowed (several numbers may share a letter)."""
import numpy as np, json, os, sys, argparse, time
D = os.environ["BETHLEN_CORPUS"]
H = os.path.dirname(os.path.abspath(__file__))
ALPHA = "abcdefghiklmnoprstuxyz"; A = len(ALPHA)
Z = np.load(os.path.join(D, os.environ.get("LM5", "lm5.npz"))); P = [Z[f"arr_{i}"] for i in range(5)]
UNI = np.exp(P[0]); UNI /= UNI.sum()
def score(pl):
    """total log-prob of the letter sequence pl (int array) under the 5-gram model, lower orders for the first 4"""
    n = len(pl); s = float(P[0][pl[0]])
    for k in range(1, min(4, n)):                       # positions 1..3 with orders 2..4
        i = 0
        for j in range(k + 1): i = i * A + int(pl[j])
        s += float(P[k][i])
    if n > 4:
        i = pl[0:n - 4].astype(np.int64)
        for k in range(1, 5): i = i * A + pl[k:n - 4 + k]
        s += float(P[4][i].sum())
    return s
def load_tokens(path, lines):
    L = [l.rstrip("\n").split("\t") for l in open(path) if l[:1] == "P" or l[:1] == "Q"]
    return [t for name, s in L if name in lines for t in s.split()], [t for _, s in L for t in s.split()]
def anneal(seq, nsym, inj, iters, rng, T0=3.0):
    if inj:
        key = rng.permutation(A)[:nsym]
    else:
        key = rng.choice(A, size=nsym, p=UNI)
    cur = score(key[seq]); best, bkey = cur, key.copy()
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.02
        new = key.copy(); r = rng.random()
        if r < 0.35:                                  # swap two numbers' letters
            a, b = rng.choice(nsym, 2, replace=False); new[a], new[b] = new[b], new[a]
        else:                                         # give one number a new letter
            a = rng.integers(nsym); l = rng.integers(A)
            if inj:
                if l in new:                          # keep injective: swap with the number holding l
                    b = int(np.where(new == l)[0][0]); new[a], new[b] = new[b], new[a]
                else: new[a] = l
            else: new[a] = l
        sc = score(new[seq])
        if sc >= cur or rng.random() < np.exp((sc - cur) / T):
            key, cur = new, sc
            if cur > best: best, bkey = cur, key.copy()
    return best, bkey
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--inj", action="store_true"); ap.add_argument("--restarts", type=int, default=40)
    ap.add_argument("--iters", type=int, default=40000); ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tokens", default=os.path.join(H, "..", "transcription.tsv"))
    ap.add_argument("--fitlines", default="P1,P2,P3,P4"); ap.add_argument("--out", default="")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    fit, alltok = load_tokens(a.tokens, a.fitlines.split(","))
    syms = sorted(set(alltok), key=lambda x: int(x)); S = {s: i for i, s in enumerate(syms)}
    seq = np.array([S[t] for t in fit]); rng = np.random.default_rng(a.seed)
    res = []; t0 = time.time()
    for r in range(a.restarts):
        b, k = anneal(seq, len(syms), a.inj, a.iters, rng); res.append((b, k))
        if not a.quiet: print(f"restart {r:2d} score {b:9.2f} per-letter {b/len(seq):.3f}  {''.join(ALPHA[x] for x in k[seq])}", flush=True)
    res.sort(key=lambda x: -x[0]); b, k = res[0]
    out = {"score_fit": b, "per_letter_fit": b / len(seq), "fitlines": a.fitlines, "inj": a.inj, "seed": a.seed,
           "restarts": a.restarts, "iters": a.iters, "key": {s: ALPHA[k[i]] for s, i in S.items()},
           "fit_plain": "".join(ALPHA[x] for x in k[seq]), "top5": [[float(x), "".join(ALPHA[y] for y in kk[seq])] for x, kk in res[:5]],
           "seconds": round(time.time() - t0, 1)}
    if a.out: json.dump(out, open(a.out, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("score_fit", "per_letter_fit", "fit_plain", "key", "seconds")}, ensure_ascii=False))
