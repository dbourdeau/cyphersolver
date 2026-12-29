#!/usr/bin/env python3
"""Statistical permutation controls for Matenadaran MS 9758 (f. 12b / p. 16).

Scores the mechanical decryption of cipher.txt (excluding all clear-text tokens in braces:
{Rx}, {առ}, and the 24 standalone plain Armenian {և} "and" words) using an independent
Classical Armenian (Grabar) character 4-gram language model built from the bundled
public-domain reference corpus corpus_grabar.txt.gz (Agathangelos, *Patmutiwn Hayots*,
5th c., 1909 critical edition via hy.wikisource.org — zero overlap with MS 9758 or
Mnatsakanyan 1974; rebuildable with build_corpus.py).

Runs two 20,000-trial controls:
  1. Full permutation: randomly permutes all 35 cipher letter values (excluding plain 'և' and numeral 'Ա').
  2. Strict partial permutation: holds the 15 Mnatsakanyan 1974 Fig. II-III letter values fixed
     and randomly permutes ONLY the 20 remaining letter values.

Usage:
  python3 control.py                           # 20,000 trials on bundled corpus_grabar.txt.gz
  python3 control.py 20000 [corpus_path]       # custom trial count and/or corpus file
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

MNATSAKANYAN_FIXED = {
    "s01", "s02", "s04a", "s04b", "s04c", "s05", "s10", "s14",
    "s21", "s23", "s25a", "s25b", "s25c", "s26", "s28", "s30",
    "s31", "s32", "s33", "s36", "s37",
}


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


def load_key_sources():
    s = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        p = l.split("\t")
        s[p[0]] = p[2]
    return s


def load_cipher():
    out = []
    for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        out.append(l.split()[1:])
    return out


class CharLM:
    """Interpolated character 4-gram language model over lowercase Classical Armenian + space."""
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
                base = t.rstrip("^")
                if base == "?":
                    if cur:
                        words.append("".join(cur))
                        cur = []
                else:
                    v = key.get(base, "")
                    if v:
                        cur.append(v.lower().replace("և", "եւ"))
        if cur:
            words.append("".join(cur))
    return " ".join(words)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    n_trials = int(args[0]) if len(args) > 0 else 20000
    corpus_path = pathlib.Path(args[1]) if len(args) > 1 else CORPUS_DEFAULT
    if not corpus_path.exists():
        print(f"ERROR: reference Armenian corpus not found at {corpus_path}", file=sys.stderr)
        print("Run 'python3 build_corpus.py' to rebuild it from hy.wikisource.org.", file=sys.stderr)
        sys.exit(1)

    corpus_text = read_corpus(corpus_path)
    lm = CharLM(corpus_text)
    key = load_key()
    lines = load_cipher()
    base_text = decode_text(lines, key)
    base_score = lm.score(base_text)

    # Group allographs so permutations permute distinct Armenian letters cleanly.
    # Exclude plain s36 (և) and numeral s37 (Ա).
    all_groups = {}
    for s, v in key.items():
        if s in ("s36", "s37"):
            continue
        all_groups.setdefault(v, []).append(s)
    all_letters = sorted(all_groups.keys())

    # Partial test: ONLY the 20 remaining letters (not in Mnatsakanyan 1974 Figs. II-III)
    new_letters = sorted([v for v, ss in all_groups.items() if not any(s in MNATSAKANYAN_FIXED for s in ss)])

    rng = random.Random(1814)

    # Control 1: Full permutation (all 35 cipher letters)
    full_scores = []
    full_ge = 0
    for _ in range(n_trials):
        perm = list(all_letters)
        rng.shuffle(perm)
        k_perm = dict(key)
        for orig_l, new_l in zip(all_letters, perm):
            for s in all_groups[orig_l]:
                k_perm[s] = new_l
        sc = lm.score(decode_text(lines, k_perm))
        full_scores.append(sc)
        if sc >= base_score:
            full_ge += 1
    full_scores.sort()
    f_mean = sum(full_scores) / n_trials
    f_std = math.sqrt(sum((x - f_mean) ** 2 for x in full_scores) / n_trials)
    f_z = (base_score - f_mean) / f_std if f_std > 0 else 0.0

    # Control 2: Partial permutation (15 Mnatsakanyan letters FIXED, 20 remaining letters shuffled)
    part_scores = []
    part_ge = 0
    for _ in range(n_trials):
        perm = list(new_letters)
        rng.shuffle(perm)
        k_perm = dict(key)
        for orig_l, new_l in zip(new_letters, perm):
            for s in all_groups[orig_l]:
                k_perm[s] = new_l
        sc = lm.score(decode_text(lines, k_perm))
        part_scores.append(sc)
        if sc >= base_score:
            part_ge += 1
    part_scores.sort()
    p_mean = sum(part_scores) / n_trials
    p_std = math.sqrt(sum((x - p_mean) ** 2 for x in part_scores) / n_trials)
    p_z = (base_score - p_mean) / p_std if p_std > 0 else 0.0

    print(f"Reference corpus: {corpus_path.name} ({len(corpus_text)} chars, {len(corpus_text.split())} words)")
    print(f"Key score (Classical Armenian 4-gram LM, excl. clear {{և}}): {base_score:.4f} nats/char ({len(all_letters)} cipher letters; {len(new_letters)} unanchored)")
    print(f"Control 1 (full {len(all_letters)}-letter shuffle, n={n_trials}): median {full_scores[n_trials//2]:.4f}, mean {f_mean:.4f} +/- {f_std:.4f}, best {full_scores[-1]:.4f}, z = {f_z:+.2f}, >= key: {full_ge}/{n_trials}")
    print(f"Control 2 (partial: 15 Mnatsakanyan letters fixed, {len(new_letters)} remaining letters shuffled, n={n_trials}): median {part_scores[n_trials//2]:.4f}, mean {p_mean:.4f} +/- {p_std:.4f}, best {part_scores[-1]:.4f}, z = {p_z:+.2f}, >= key: {part_ge}/{n_trials}")


if __name__ == "__main__":
    main()
