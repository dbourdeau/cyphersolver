"""Key test for telegrams in four shifted alphabets (numbers 1-26, 27-52, 53-78, 79-100; 00 = 100).

Repeats the figures of the *_MEASURE.txt files that name this script, from ../transcriptions and ../keys.

Run:  python key_test.py quijote.txt [telegram ...]
  quijote.txt  Don Quijote, Project Gutenberg #2000, plain text UTF-8 (the same
               file is in the Zenodo record 10.5281/zenodo.25595075)
  telegram     file name without .txt (default: the five in TELEGRAMS)
Needs numpy. Takes less than a minute for the five.

A row that no number of the telegram uses cannot be measured. It is shown as "-",
and keys that differ only there count as one key.
"""
import re, sys, unicodedata
from pathlib import Path
import numpy as np

TELEGRAMS = ["118-p065", "155-p090", "78-p206", "320_1-p132", "193_2-p006"]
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


def runs(name):
    """Runs of numbers in cipher. Clear words cut a run; line ends and struck groups do not."""
    text = (HERE / "transcriptions" / f"{name}.txt").read_text(encoding="utf-8")
    body = "".join(l for l in text.splitlines(True) if not l.startswith("#"))
    body = re.sub(r"<[^>]*>|/", " ", body)
    return [r for r in ([int(x) or 100 for x in s.split()] for s in re.split(r"\[[^\]]*\]", body)) if r]


def windows(rs):
    """All sequences of four numbers inside one run."""
    return np.array([r[i:i + 4] for r in rs for i in range(len(r) - 3)], dtype=int).reshape(-1, 4) - 1


def halves(rs):
    """The first half of the numbers and the rest."""
    left, a, b = sum(map(len, rs)) // 2, [], []
    for r in rs:
        a.append(r[:left]); b.append(r[left:]); left = max(0, left - len(r))
    return a, b


def key_of(name):
    """Starting letters from ../keys; None for a row the key file leaves open."""
    rows = dict(l.split("\t")[:2] for l in (HERE / "keys" / f"{name}.tsv").read_text(encoding="utf-8").splitlines()[1:])
    return [None if rows[n] == "?" else ord(rows[n]) - 97 for n in ("01", "27", "53", "79")]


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


def best(s, used, n=1):
    """The n best keys, letting an unused row stay at 0."""
    s = s[tuple(slice(None) if u else slice(0, 1) for u in used)]
    top = np.argsort(-s, axis=None)[:n]
    return [(float(s.flat[i]), [int(v) for v in np.unravel_index(i, s.shape)]) for i in top]


def name_of(key, used):
    return "".join(chr(65 + k) if u else "-" for k, u in zip(key, used))


def test(name, lm):
    rs, key = runs(name), key_of(name)
    g = np.concatenate(rs)
    n = [int(((g - 1) // 26 == r).sum()) for r in range(4)]
    used = [c > 0 for c in n]
    assert [k is not None for k in key] == used, "key file and transcription disagree on the rows in use"
    key = [k or 0 for k in key]
    w = windows(rs)
    print(f"\n{name}: {len(g)} groups, {len(set(g.tolist()))} different, {len(w)} sequences of four")
    print("groups in rows 1-26, 27-52, 53-78, 79-100: " + ", ".join(map(str, n)))
    s = every_key(w, lm)
    (s1, k1), (s2, k2) = best(s, used, 2)
    print(f"all 456,976 keys: best {name_of(k1, used)} {s1:.3f}; next {name_of(k2, used)} {s2:.3f}; margin {s1 - s2:.3f}; key file {name_of(key, used)}")
    for r in range(4):
        if used[r]:
            alt = sorted(((float(s[tuple(key[:r] + [d] + key[r + 1:])]), chr(65 + d)) for d in range(26)), reverse=True)[:3]
            print(f"  row {r + 1} alone, the others fixed: " + ", ".join(f"{c} {v:.3f}" for v, c in alt))
    a, b = halves(rs)
    na = [any((x - 1) // 26 == r for q in a for x in q) for r in range(4)]
    sa, ka = best(every_key(windows(a), lm), na)[0]
    wb = windows(b)
    if all(x or not y for x, y in zip(na, used)):
        print(f"search on the first {sum(map(len, a))} groups alone: {name_of(ka, na)} {sa:.3f}; the other {sum(map(len, b))} groups with that key: {score(wb, ka, lm):.3f}")
    else:
        print(f"search on the first {sum(map(len, a))} groups alone: {name_of(ka, na)} {sa:.3f}; a row used only later stays open")
    rng = np.random.default_rng(1917)
    other = [q for q in rng.integers(0, 26, (2000, 4)) if name_of(q, used) != name_of(key, used)]
    rnd = max(score(w, q, lm) for q in other)
    shf = max(score(w, key, lm, rng.permutation(100)) for _ in range(2000))
    print(f"best of {len(other)} random keys: {rnd:.3f}; best of 2000 shuffled keys: {shf:.3f} (seed 1917)")


if __name__ == "__main__":
    lm = model(sys.argv[1])
    for t in sys.argv[2:] or TELEGRAMS:
        test(t, lm)
