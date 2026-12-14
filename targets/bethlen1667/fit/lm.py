#!/usr/bin/env python3
"""Dense character 5-gram model (Witten-Bell interpolation) over the folded 22-letter alphabet.
Built from corpus_hu.txt (Bethlen's Hungarian letters, RMPE 6 vol. 1; letters 70, 71 and the planted-control letter excluded).
Saves lm5.npz next to the corpus. Usage: python3 lm.py"""
import numpy as np, os
D = os.environ["BETHLEN_CORPUS"]
ALPHA = "abcdefghiklmnoprstuxyz"
A = len(ALPHA); IDX = {ch: i for i, ch in enumerate(ALPHA)}
def encode(s): return np.array([IDX[c] for c in s if c in IDX], dtype=np.int64)
def build(lines, order=5):
    seqs = [encode(l) for l in lines if l]
    P = []
    # order 1
    c1 = np.zeros(A);
    for s in seqs: c1 += np.bincount(s, minlength=A)
    p = (c1 + 1) / (c1.sum() + A); P.append(p)
    for n in range(2, order + 1):
        cnt = np.zeros(A ** n)
        for s in seqs:
            if len(s) < n: continue
            idx = np.zeros(len(s) - n + 1, dtype=np.int64)
            for k in range(n): idx = idx * A + s[k:len(s) - n + 1 + k]
            cnt += np.bincount(idx, minlength=A ** n)
        cnt = cnt.reshape(-1, A)                       # rows: history (n-1 letters), cols: next letter
        ch = cnt.sum(1, keepdims=True); t = (cnt > 0).sum(1, keepdims=True)
        # lower-order prob for history (h1..h_{n-1}) is P_{n-1}(w | h2..h_{n-1}): row (index % A^(n-2)) of the previous table
        lower = P[-1].reshape(-1, A)[np.arange(A ** (n - 1)) % (A ** (n - 2))] if n > 2 else np.tile(P[-1].reshape(1, A), (A, 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            pn = np.where(ch > 0, (cnt + t * lower) / (ch + t), lower)
        P.append(pn.reshape(-1))
    return [np.log(p).astype(np.float32) for p in P]
if __name__ == "__main__":
    import sys
    suf = sys.argv[1] if len(sys.argv) > 1 else ""
    lines = open(os.path.join(D, "corpus_hu%s.txt" % suf)).read().split("\n")
    P = build(lines)
    np.savez_compressed(os.path.join(D, "lm5%s.npz" % suf), *P)
    # sanity: per-letter log-prob on the held-out letter
    h = encode(open(os.path.join(D, "corpus_heldout_letter%s.txt" % suf)).read())
    lp = P[4]; i = np.zeros(len(h) - 4, dtype=np.int64)
    for k in range(5): i = i * A + h[k:len(h) - 4 + k]
    print("held-out letter mean log-prob per letter (5-gram):", float(lp[i].mean()), "uniform:", float(np.log(1 / A)))
