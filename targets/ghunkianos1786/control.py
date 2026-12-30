#!/usr/bin/env python3
"""Statistical permutation control for Ghunkianos Ashtaraketsi (Matenadaran MS 10853, 1786-1788).

Scores the mechanical decryption of the linguistic cipher passages P03-P05 (colophon, family
genealogy, cat-and-mouse quatrain, living relatives — excluding the two f. 11b alphabetic
drills P01-P02 and all plain Armenian clear-text words in braces) using a Classical Armenian
(Grabar) character 4-gram language model built from the bundled public-domain reference corpus
corpus_grabar.txt.gz (Agathangelos, Patmutiwn Hayots, 5th c., 1909 critical edition).

Usage:
  python3 control.py                           # 20,000 random key permutations
  python3 control.py 20000 [corpus_path]       # custom trial count and/or corpus path
"""
import collections
import gzip
import math
import pathlib
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
CORPUS_DEFAULT = H / "corpus_grabar.txt.gz"


def read_corpus(path: pathlib.Path) -> str:
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8").read()
    return path.read_text(encoding="utf-8")


def load_key():
    k = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        p = l.split("\t")
        k[p[0]] = p[1]
    return k


def load_prose_cipher():
    out = []
    for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        parts = l.split()
        if parts[0].startswith(("P01.", "P02.")):
            continue
        out.append(parts[1:])
    return out


class CharLM:
    def __init__(self, text: str):
        clean = " " + re.sub(r"\s+", " ", text.lower().replace("և", "եւ")).strip() + " "
        self.c1 = collections.Counter()
        self.c2 = collections.Counter()
        self.c3 = collections.Counter()
        self.c4 = collections.Counter()
        n = len(clean)
        for i in range(n):
            self.c1[clean[i]] += 1
            if i + 2 <= n:
                self.c2[clean[i:i+2]] += 1
            if i + 3 <= n:
                self.c3[clean[i:i+3]] += 1
            if i + 4 <= n:
                self.c4[clean[i:i+4]] += 1
        self.total = n
        self.V = len(self.c1)

    def logp(self, g4: str) -> float:
        if g4 in self.c4:
            return math.log(self.c4[g4] / self.c3[g4[:3]])
        g3 = g4[1:]
        if g3 in self.c3:
            return math.log(0.4 * self.c3[g3] / self.c2[g3[:2]])
        g2 = g4[2:]
        if g2 in self.c2:
            return math.log(0.16 * self.c2[g2] / self.c1[g2[0]])
        c = self.c1.get(g4[3], 0) + 0.5
        return math.log(0.064 * c / (self.total + 0.5 * self.V))

    def score(self, text: str) -> float:
        s = " " + re.sub(r"\s+", " ", text.lower().replace("և", "եւ")).strip() + " "
        if len(s) < 4:
            return -20.0
        tot = 0.0
        cnt = 0
        for i in range(len(s) - 3):
            tot += self.logp(s[i:i+4])
            cnt += 1
        return tot / cnt


def decode_text(lines, key):
    words = []
    for toks in lines:
        cur = []
        for t in toks:
            if t == "/":
                if cur:
                    words.append("".join(cur))
                    cur = []
            elif (t.startswith("{") and t.endswith("}")) or (t.startswith("[") and t.endswith("]")):
                continue
            else:
                v = key.get(t, "")
                if v:
                    cur.append(v.lower().replace("և", "եւ"))
        if cur:
            words.append("".join(cur))
    return " ".join(words)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    n_trials = int(args[0]) if len(args) > 0 else 20000
    corpus_path = pathlib.Path(args[1]) if len(args) > 1 else CORPUS_DEFAULT
    corpus_text = read_corpus(corpus_path)
    lm = CharLM(corpus_text)
    key = load_key()
    lines = load_prose_cipher()

    used = sorted({t for toks in lines for t in toks if t != "/" and not t.startswith("{")})
    base_text = decode_text(lines, key)
    base_score = lm.score(base_text)

    used_vals = [key[s] for s in used]
    rng = random.Random(1786)
    scores = []
    ge = 0
    for _ in range(n_trials):
        perm = list(used_vals)
        rng.shuffle(perm)
        kp = dict(zip(used, perm))
        sc = lm.score(decode_text(lines, kp))
        scores.append(sc)
        if sc >= base_score:
            ge += 1
    scores.sort()
    mean = sum(scores) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in scores) / n_trials)
    z = (base_score - mean) / std if std > 0 else 0.0
    print(f"Reference corpus: {corpus_path.name} ({len(corpus_text)} chars, {len(corpus_text.split())} words)")
    print(f"Observed cipher signs in P03-P05: {len(used)} / {len(key)}")
    print(f"Key score (Classical Armenian 4-gram LM on P03-P05): {base_score:.4f} nats/char")
    print(f"Control (full {len(used)}-sign shuffle, n={n_trials}): median {scores[n_trials//2]:.4f}, mean {mean:.4f} +/- {std:.4f}, best {scores[-1]:.4f}, z = {z:+.2f}, >= key: {ge}/{n_trials}")


if __name__ == "__main__":
    main()
