#!/usr/bin/env python3
"""Run the test of ../CRITERION.md. Usage: python3 -I -B test.py (from anywhere)."""
import gzip, json, random, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[2]
SEED, TRIALS = 1442, 10000


def plain(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha() and c.isascii())


def load():
    key = {}
    for line in (HERE.parent / "key.tsv").read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        if f[0] == "E":
            key[f[1]] = f[2]
    rows = [l.split("\t") for l in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
            if l.startswith("R")]
    runs = {r[0]: r[2].split() for r in rows}
    with gzip.open(ROOT / "lang" / "lexicons" / "es.json.gz", "rt", encoding="utf-8") as fh:
        words = {plain(w) for w in json.load(fh)}
    return key, runs, {w for w in words if len(w) >= 3}


def cut(text, words):
    """Most letters inside lexicon words of 3+ letters; returns (letters covered, cut)."""
    best = [(0, 0, [])]
    for i in range(1, len(text) + 1):
        cov, neg, seg = best[i - 1]
        cand = [(cov, neg, seg + [("?", text[i - 1])])]
        for j in range(0, i - 2):
            if text[j:i] in words:
                cov, neg, seg = best[j]
                cand.append((cov + i - j, neg - 1, seg + [("w", text[j:i])]))
        best.append(max(cand, key=lambda c: (c[0], c[1])))
    return best[-1][0], best[-1][2]


def score(key, runs, words):
    covered = total = 0
    for name in ("R4", "R6"):
        text = plain("".join(key.get(g, "") for g in runs[name]))
        covered += cut(text, words)[0]
        total += len(text)
    return covered / total


def main():
    key, runs, words = load()
    for name, groups in runs.items():
        values = [key.get(g, "?") for g in groups]
        print(name, " ".join(groups), "->", "|".join(values))
    for name in ("R4", "R6"):
        text = plain("".join(key.get(g, "") for g in runs[name]))
        print(name, "cut:", " ".join(("" if k == "w" else "?") + v for k, v in cut(text, words)[1]))
    missing = [g for n in ("R4", "R6") for g in runs[n] if g not in key]
    real = score(key, runs, words)
    rng = random.Random(SEED)
    codes, values = list(key), list(key.values())
    scores = []
    for _ in range(TRIALS):
        rng.shuffle(values)
        scores.append(score(dict(zip(codes, values)), runs, words))
    reach = sum(s >= real for s in scores)
    print("groups without a value in R4 and R6:", missing)
    print("real score: %.3f" % real)
    print("shuffled keys: %d, best %.3f, mean %.3f, reaching the real score: %d"
          % (TRIALS, max(scores), sum(scores) / TRIALS, reach))
    print("numeric pass:", not missing and reach < TRIALS / 1000)


if __name__ == "__main__":
    main()
