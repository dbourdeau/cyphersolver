#!/usr/bin/env python3
"""Held-out tests for 2238 under the frozen key (key.json).
(a) decode P5-P7, mean log-prob per letter; (b) 2,000 keys with the frozen letters dealt at random to the numbers;
(c) 5 fits to shuffled P1-P4, their keys applied to P5-P7; (d) planted control from a Bethlen letter not in the model.
Writes heldout_result.json."""
import json, os, hashlib, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..")
sys.path.insert(0, H)
from solve import score, anneal, ALPHA, A, load_tokens
K = json.load(open(os.path.join(R,"key.json")))
IDX = {c: i for i, c in enumerate(ALPHA)}
fit, allt = load_tokens(os.path.join(R, "transcription.tsv"), ["P1", "P2", "P3", "P4"])
hold, _ = load_tokens(os.path.join(R, "transcription.tsv"), ["P5", "P6", "P7"])
syms = sorted(set(allt), key=int); S = {s: i for i, s in enumerate(syms)}
key = np.array([IDX[K[s]] for s in syms]); hs = np.array([S[t] for t in hold]); fs = np.array([S[t] for t in fit])
out = {}
real = score(key[hs]) / len(hs)
out["heldout_plain"] = "".join(ALPHA[x] for x in key[hs]); out["heldout_mean_logp"] = real
rng = np.random.default_rng(2026)
rand = [score(rng.permutation(key)[hs]) / len(hs) for _ in range(2000)]
out["random_keys_n"] = 2000; out["random_keys_max"] = max(rand); out["random_keys_mean"] = float(np.mean(rand))
out["random_keys_ge_real"] = int(sum(r >= real for r in rand))
# (c) shuffled-fit control
sh = []
for s in range(5):
    perm = np.random.default_rng(100 + s).permutation(fs)
    b, k = max((anneal(perm, len(syms), True, 60000, np.random.default_rng(1000 * s + r)) for r in range(40)), key=lambda x: x[0])
    sh.append({"fit_per_letter": b / len(fs), "heldout_mean_logp": score(k[hs]) / len(hs), "fit_plain": "".join(ALPHA[x] for x in k[perm])})
out["shuffled_fits"] = sh
out["real_fit_per_letter"] = score(key[fs]) / len(fs)
# (d) planted control: 135 letters of a Bethlen letter kept out of the model, random injective key on the same 20 numbers
txt = open(os.path.join(os.environ["BETHLEN_CORPUS"], "corpus_heldout_letter.txt")).read()
best = None
for st in range(0, len(txt) - 135, 7):
    w = txt[st:st + 135]
    if len(set(w)) == 20: best = w; break
if best is None:
    best = max((txt[st:st + 135] for st in range(0, len(txt) - 135, 7)), key=lambda w: len(set(w)))
letters = sorted(set(best)); pk = np.random.default_rng(77).permutation(len(letters))   # letter -> number index
c2 = np.array([pk[letters.index(ch)] for ch in best]); n2 = len(letters)
pf, ph = c2[:90], c2[90:]
b, k = max((anneal(pf, n2, True, 60000, np.random.default_rng(5000 + r)) for r in range(40)), key=lambda x: x[0])
dec = "".join(ALPHA[x] for x in k[c2])
out["planted"] = {"plain": best, "distinct_letters": n2, "decoded": dec,
                  "fit_correct": sum(a == b for a, b in zip(dec[:90], best[:90])) / 90,
                  "heldout_correct": sum(a == b for a, b in zip(dec[90:], best[90:])) / len(best[90:])}
json.dump(out, open(os.path.join(os.environ["BETHLEN_CORPUS"], "heldout_result.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
