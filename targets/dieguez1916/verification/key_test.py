"""Key test for two telegrams in one table of four shifted alphabets (numbers 1-26, 27-52, 53-78, 79-100; 00 = 100).

Repeats the figures of MEASURE.txt from the files in ../transcriptions.

Run:  python key_test.py quijote.txt
  quijote.txt  Don Quijote, Project Gutenberg #2000, plain text UTF-8 (the same
               file is in the Zenodo record 10.5281/zenodo.25595075)
Needs numpy. Takes less than a minute.
"""
import re, sys, unicodedata
from pathlib import Path
import numpy as np

KEY = "VOES"
HERE = Path(__file__).resolve().parent.parent
AL = "abcdefghijlmn\u00f1opqrstuvxyz"          # 25 letters, k and w folded below
A = len(AL)
FOLD = np.array([AL.index({"k": "q", "w": "v"}.get(c, c)) for c in "abcdefghijklmnopqrstuvwxyz"])


def model(path):
    """Log probability of a letter after the three before it, smoothed with shorter sequences."""
    t = Path(path).read_text(encoding="utf-8").lower().replace("\u00f1", "#")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not "\u0300" <= c <= "\u036f")
    t = re.sub("[^a-z\u00f1]", "", t.replace("#", "\u00f1")).translate({107: None, 119: None})
    n = np.array([AL.index(c) for c in t])
    code, count = n, [np.bincount(n, minlength=A).astype(float)]
    for k in (2, 3, 4):
        code = code[:-1] * A + n[k - 1:]
        count.append(np.bincount(code, minlength=A ** k).astype(float))
    p = (count[0] + 1) / (len(n) + A)
    for k in (1, 2, 3):
        shorter = np.tile(p, A if k > 1 else 1).reshape(-1, A)
        p = ((count[k].reshape(-1, A) + 5 * shorter) / (count[k - 1].reshape(-1, 1) + 5)).ravel()
    return np.log(p)


def score(w, key, lm, perm=None):
    w = w if perm is None else perm[w]
    x = FOLD[(w % 26 + np.asarray(key)[w // 26]) % 26]
    return lm[((x[:, 0] * A + x[:, 1]) * A + x[:, 2]) * A + x[:, 3]].mean()


def every_key(w, lm):
    """Scores of the 26^4 = 456,976 keys, as an array [row1, row2, row3, row4]."""
    out = np.zeros((26,) * 4)
    k2, k3 = [m.ravel() for m in np.meshgrid(range(26), range(26), indexing="ij")]
    row, col = w // 26, w % 26
    for a in range(26):
        for b in range(26):
            keys = np.stack([np.full(676, a), np.full(676, b), k2, k3])
            code = 0
            for j in range(4):
                code = code * A + FOLD[(col[:, j] + keys[row[:, j]].T) % 26]
            out[a, b] = lm[code].mean(axis=1).reshape(26, 26)
    return out


def windows(name):
    """All sequences of four numbers inside one run in cipher. Clear words cut a run; line ends and struck groups do not."""
    text = (HERE / "transcriptions" / f"{name}.txt").read_text(encoding="utf-8")
    body = "".join(l for l in text.splitlines(True) if not l.startswith("#"))
    out = []
    for run in re.split(r"\[[^\]]*\]", re.sub(r"<[^>]*>|/", " ", body)):
        g = [int(x) or 100 for x in run.split()]
        out += [g[i:i + 4] for i in range(len(g) - 3)]
    return np.array(out, dtype=int).reshape(-1, 4) - 1


def name(key):
    return "".join(chr(65 + int(k)) for k in key)


def main():
    lm = model(sys.argv[1])
    key = [ord(c) - 65 for c in KEY]
    w = {t: windows(t) for t in ("t1", "t2")}
    w["both"] = np.concatenate([w["t1"], w["t2"]])
    for t, v in w.items():
        s = every_key(v, lm)
        top = np.argsort(-s, axis=None)[:3]
        rank = int((s > s[tuple(key)]).sum()) + 1
        print(f"all 456,976 keys on {t} ({len(v)} sequences): "
              + ", ".join(f"{name(np.unravel_index(i, s.shape))} {s.flat[i]:.3f}" for i in top)
              + f"; {KEY} {s[tuple(key)]:.3f}, place {rank}")
    rng = np.random.default_rng(1917)
    other = [q for q in rng.integers(0, 26, (2000, 4)) if name(q) != KEY]
    for t, v in w.items():
        rnd = max(score(v, q, lm) for q in other)
        shf = max(score(v, key, lm, rng.permutation(100)) for _ in range(2000))
        print(f"{t}: best of {len(other)} random keys {rnd:.3f}; best of 2000 shuffled keys {shf:.3f} (seed 1917)")


main()
