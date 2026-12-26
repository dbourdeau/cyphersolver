#!/usr/bin/env python3
"""Rebuild the copyist's key of letter no. 5 (BnF NAF 6638) from the clear text copied in the same volume.

Monotone alignment (EM, banded forward-backward) of cipher tokens to the letters of the clear text. Each token emits
0 to 9 letters; letters of the clear may be skipped at a cost. Start values: Angus Robinson's seure1558 key only (his
labels through codes_S_to_robinson_labels.json). No value of key.tsv, key_frozen_v1.tsv or key_table_working.tsv is
read here, and no language model is used.

  python align_key.py train   -> key_from_clear_v1.tsv (images 41, 47-52 and the clear up to "aultrem" only)
  python align_key.py cv      -> check inside the training pages (image 52 left out)
"""
import collections
import json
import math
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
MAXW = 9
P_SKIP = 0.01
ALPHA = 1.0
SEED_W = 2.0
ITERS = 12
BAND = 160
SPLIT_WORDS = "autrementditeorellana"


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if "a" <= c <= "z")
    return s.replace("v", "u").replace("j", "i")


def load_tsv(name):
    rows = []
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#") and "\t" in line:
            lid, raw = line.split("\t", 1)
            rows.append((lid, raw))
    return rows


def cipher(name):
    out = []
    for lid, raw in load_tsv(name):
        for k, t in enumerate([t for t in raw.split("|") if t], 1):
            out.append((f"{lid}.{k}", t.split("/")[0]))
    return out


def clear():
    """Normalised letters with their word index; words list."""
    letters, owner, words = [], [], []
    for lid, raw in load_tsv("clear_no4_f041-f046.tsv"):
        for w in re.split(r"[\s'{}]+", raw):
            n = norm(w)
            if n:
                words.append((lid, w))
                letters.append(n)
                owner += [len(words) - 1] * len(n)
    return "".join(letters), owner, words


def robinson_seeds():
    """Robinson's values for the S codes; literal text for the few clear syllables (L_)."""
    vals = {}
    for line in (HERE / "robinson_values.tsv").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or "\t" not in line:
            continue
        lab, v = line.split("\t")
        vals[lab] = v
    labs = json.loads((HERE / "codes_S_to_robinson_labels.json").read_text(encoding="utf-8"))
    return {c: norm(vals[l]) for c, l in labs.items() if l in vals}


def is_dup(pos):
    """The copyist's eye-skip on image 41 (25 signs, f041.10.5 to f041.11.12): not used for training."""
    m = re.match(r"f041\.(\d+)\.(\d+)$", pos)
    if not m:
        return False
    a = (int(m.group(1)), int(m.group(2)))
    return (10, 5) <= a <= (11, 12)


def logadd(a, b):
    if a == -math.inf:
        return b
    if b == -math.inf:
        return a
    if a < b:
        a, b = b, a
    return a + math.log1p(math.exp(b - a))


class Model:
    def __init__(self, text, seeds):
        n = len(text)
        self.uni = {c: k / n for c, k in collections.Counter(text).items()}
        self.seeds = seeds
        self.counts = {}
        self.cache = {}

    def base(self, w):
        if not w:
            return 0.08
        p = 0.85 if len(w) == 1 else 0.07 * 0.5 ** (len(w) - 1)
        for c in w:
            p *= self.uni.get(c, 1e-4)
        return p

    def row(self, c):
        if c not in self.cache:
            d = dict(self.counts.get(c, {}))
            if c in self.seeds:
                s = self.seeds[c]
                d[s] = d.get(s, 0) + SEED_W
            elif c.startswith("L_"):
                s = norm(c[2:])
                d[s] = d.get(s, 0) + SEED_W
            self.cache[c] = (d, sum(d.values()) + ALPHA)
        return self.cache[c]

    def lp(self, c, w):
        d, tot = self.row(c)
        return math.log((d.get(w, 0) + ALPHA * self.base(w)) / tot)

    def set_counts(self, counts):
        self.counts = counts
        self.cache = {}


def trellis(codes, text, model, centre, band, viterbi):
    """Forward pass over tokens; F[i] maps text position j to a score after i tokens."""
    I, J = len(codes), len(text)
    ls = math.log(P_SKIP)
    join = max if viterbi else logadd
    F = [None] * (I + 1)
    back = [None] * (I + 1)
    F[0] = {0: 0.0}
    back[0] = {}
    lo0, hi0 = 0, min(J, band)
    for j in range(1, hi0 + 1):
        F[0][j] = F[0][j - 1] + ls
        back[0][j] = "s"
    E = []
    for i in range(1, I + 1):
        c = codes[i - 1]
        lo, hi = max(0, centre[i] - band), min(J, centre[i] + band)
        if i == I:
            hi = J
        prev, cur, bk, em = F[i - 1], {}, {}, {}
        for j in range(lo, hi + 1):
            best, bp = -math.inf, None
            for k in range(0, MAXW + 1):
                p = prev.get(j - k)
                if p is None:
                    continue
                w = text[j - k:j]
                e = em.get(w)
                if e is None:
                    e = em[w] = model.lp(c, w)
                v = p + e
                if viterbi:
                    if v > best:
                        best, bp = v, k
                else:
                    best = logadd(best, v)
            q = cur.get(j - 1)
            if q is not None:
                if viterbi:
                    if q + ls > best:
                        best, bp = q + ls, "s"
                else:
                    best = logadd(best, q + ls)
            if best > -math.inf:
                cur[j] = best
                bk[j] = bp
        F[i], back[i] = cur, bk
        E.append(em)
    return F, back, E


def viterbi(codes, text, model, centre, band):
    F, back, _ = trellis(codes, text, model, centre, band, True)
    i, j = len(codes), len(text)
    spans = [None] * len(codes)
    while i > 0 or j > 0:
        b = back[i][j]
        if b == "s":
            j -= 1
        else:
            spans[i - 1] = (j - b, j)
            i, j = i - 1, j - b
    return spans, F[len(codes)][len(text)]


def expected(codes, text, model, centre, band):
    F, _, E = trellis(codes, text, model, centre, band, False)
    ls = math.log(P_SKIP)
    I, J = len(codes), len(text)
    total = F[I][J]
    counts = collections.defaultdict(lambda: collections.defaultdict(float))
    B = {J: 0.0}
    for j in range(J - 1, min(F[I]) - 1, -1):
        B[j] = B[j + 1] + ls
    for i in range(I, 0, -1):
        prev, em, c = F[i - 1], E[i - 1], codes[i - 1]
        NB = {}
        for j0 in prev:
            acc = -math.inf
            for k in range(0, MAXW + 1):
                b = B.get(j0 + k)
                if b is None:
                    continue
                w = text[j0:j0 + k]
                e = em.get(w)
                if e is None:
                    continue
                v = e + b
                acc = logadd(acc, v)
                g = prev[j0] + v - total
                if g > -12:
                    counts[c][w] += math.exp(g)
            NB[j0] = acc
        for j0 in sorted(NB, reverse=True):
            if j0 + 1 in NB:
                NB[j0] = logadd(NB[j0], NB[j0 + 1] + ls)
        B = NB
    return {c: dict(d) for c, d in counts.items()}, total


def fit(codes, text, seeds, log=True):
    model = Model(text, seeds)
    # expected letters per token from the seeds gives a better first diagonal than a straight line
    w = [len(seeds[c]) if c in seeds else 1 for c in codes]
    tot, acc, centre = sum(w), 0, [0]
    for x in w:
        acc += x
        centre.append(round(acc * len(text) / tot))
    band = BAND
    for it in range(ITERS):
        counts, ll = expected(codes, text, model, centre, band)
        model.set_counts(counts)
        spans, _ = viterbi(codes, text, model, centre, band)
        centre = [0] + [b for _, b in spans]
        band = max(60, band - 15)
        if log:
            print(f"  iteration {it + 1}: log-likelihood {ll:.1f}", flush=True)
    return model, spans


def hard_key(codes, text, spans, seeds):
    """One value per code: the most frequent aligned value; Robinson's value counts as SEED_W occurrences."""
    seen = collections.defaultdict(collections.Counter)
    for c, (a, b) in zip(codes, spans):
        seen[c][text[a:b]] += 1
    key = {}
    for c in set(codes) | set(seeds):
        cnt = collections.Counter(seen[c])
        n = sum(cnt.values())
        if c in seeds:
            cnt[seeds[c]] += SEED_W
        v = sorted(cnt.items(), key=lambda x: (-x[1], len(x[0]), x[0]))[0][0]
        key[c] = (v, seen[c][v], n, "clear" if n else "seure1558 only")
    return key


def train_split():
    tr = [(p, c) for p, c in cipher("transcription_f041_f047-f052.tsv") if not is_dup(p)]
    text, _, _ = clear()
    dup = norm("asseurement toutes l'esper")
    at = text.index(dup)
    text = text[:at] + text[at + len(dup):]
    k = text.index(norm("aultrement ditte Orellana")) + len(norm("aultrem"))
    return [c for _, c in tr], text[:k], text[k:], tr


def decode(codes, key):
    return "".join(key[c][0] if c in key else "?" for c in codes)


def edit(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def accuracy(dec, ref):
    return 1 - edit(dec, ref) / len(ref)


def main():
    codes, text, _, tr = train_split()
    seeds = robinson_seeds()
    if sys.argv[1] == "cv":
        # page 52 left out: its start in the clear is set by the literal words around the page break
        cut = next(i for i, (p, _) in enumerate(tr) if p.startswith("f052"))
        k = text.index(norm("augmenté à don Alvaro"))
        model, spans = fit(codes[:cut], text[:k], seeds)
        key = hard_key(codes[:cut], text[:k], spans, seeds)
        d = decode(codes[cut:], key)
        print("in-sample", round(accuracy(decode(codes[:cut], key), text[:k]), 4))
        print("image 52 left out", round(accuracy(d, text[k:]), 4))
        print(d)
        print(text[k:])
        rob = {c: (v,) for c, v in seeds.items()}
        print("Robinson only", round(accuracy(decode(codes[cut:], rob), text[k:]), 4))
        return
    model, spans = fit(codes, text, seeds)
    key = hard_key(codes, text, spans, seeds)
    out = ["# Key of the copyist's signs rebuilt from the clear text (images 41, 47-52 against images 41-45 only)",
           "code\tvalue\thits\toccurrences\tbasis"]
    for c in sorted(key):
        v, h, n, b = key[c]
        out.append(f"{c}\t{v}\t{h}\t{n}\t{b}")
    (HERE / "key_from_clear_v1.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("in-sample", round(accuracy(decode(codes, key), text), 4), "codes", len(key))


if __name__ == "__main__":
    main()
