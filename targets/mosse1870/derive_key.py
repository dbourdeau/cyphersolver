"""Find the key from the cipher text alone: try every alphabet that runs in order, forwards or backwards, from any
starting number and wrapping round, with up to four of the letters c j k q u v w x y left out, and score the text it
gives with the German letter model de-modern of lang/ (order 4, no spaces). Nothing about the text is given.

    python derive_key.py --check   prints the best rule per key file and compares it with the key"""
import itertools
import sys

import decode as d

sys.path.insert(0, str(d.H.parents[1]))
from lang import lm  # noqa: E402

M = lm.load("de-modern", order=4, spaces=False)
SKIP = {'1"', "145", "205", "1825"}   # signs that stand for two letters; left out of the search
A26 = "abcdefghijklmnopqrstuvwxyz"


def number(t):
    return A26.replace("j", "").index(t) + 1 if t.isalpha() else int(t)


def score(txt):
    x = M.encode(txt)
    return float(M.score_idx(x)) / max(1, len(x) - 3)


def search(keyfile):
    seq = [number(t) for doc, k in d.DOCS.items() if k == keyfile for w in d.cipher_words(doc) for t in w
           if t not in SKIP and d.value(doc, t) and t in d.KEYS[doc]]
    top, out = max(seq), {}
    for n in range(5):
        for drop in itertools.combinations("cjkquvwxy", n):
            al = [c for c in A26 if c not in drop]
            if len(al) < top:
                continue
            for step in (1, -1):
                for start in range(len(al)):
                    txt = "".join(al[(step * (v - 1 - start)) % len(al)] for v in seq)
                    if txt not in out:
                        out[txt] = (score(txt), f"{len(al)} letters, without {''.join(drop) or 'none'}, "
                                    f"{'forwards' if step == 1 else 'backwards'}, a = {start + 1}")
    ranked = sorted(((s, r, t) for t, (s, r) in out.items()), reverse=True)
    key = "".join(d.KEYS[doc][t] for doc, k in d.DOCS.items() if k == keyfile for w in d.cipher_words(doc) for t in w
                  if t not in SKIP and t in d.KEYS[doc])
    best = ranked[0]
    other = next(x for x in ranked if sum(a != b for a, b in zip(x[2], best[2])) > 0.3 * len(best[2]))
    return best, other, key, len(ranked)


if __name__ == "__main__":
    bad = False
    for kf in dict.fromkeys(d.DOCS.values()):
        best, other, key, n = search(kf)
        same = best[2] == key
        bad |= not same
        print(f"{kf}: {n} different texts; best {best[0]:.2f} per letter: {best[1]}; best really different text {other[0]:.2f}")
        print("   ", best[2][:90], "| same letters as the key file" if same else "| NOT the key file")
    if "--check" in sys.argv and bad:
        sys.exit("MISMATCH")
