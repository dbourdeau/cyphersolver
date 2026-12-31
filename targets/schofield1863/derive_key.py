#!/usr/bin/env python3
"""Recover the 5-column Africa route of schofield1863 from raw ciphertext alone using an external English LM.

Exhaustively scores all 5! * 2^5 = 3,840 candidate 5-column routes (with one bottom check word per column
at R14 and the omitted final R1 C2 cell) using an unbiased cross-cell word-bigram LM built directly from
lang/corpora/en-gutenberg.txt — zero codewords and zero target-specific phrases hardcoded.

Run from repository root:
    python3 targets/schofield1863/derive_key.py --check
"""
import collections
import importlib.util
import itertools
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import corpora  # noqa: E402

_spec = importlib.util.spec_from_file_location("schofield1863_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def build_word_bigram_lm():
    raw = corpora.text(["en-gutenberg"])
    words = re.findall(r"[a-z]+", raw.lower())
    unigrams = collections.Counter(words)
    bigrams = collections.Counter(zip(words, words[1:]))
    total = len(words)
    vocab = len(unigrams)

    def logp(w1, w2):
        p2 = (unigrams[w2] + 0.5) / (total + 0.5 * vocab)
        c1 = unigrams[w1]
        if c1 == 0:
            return math.log(p2)
        c12 = bigrams.get((w1, w2), 0)
        return math.log((c12 + p2) / (c1 + 1.0))

    return logp


def decode_candidate(chunks, route):
    grid = [[None] * 5 for _ in range(13)]
    for ch, (direction, col1) in zip(chunks, route):
        col = col1 - 1
        seq = ch[1:][::-1] if direction == "up" else ch[:13]
        for r in range(13):
            grid[r][col] = seq[r]
    return grid


def score_grid(grid, logp):
    cells = []
    for row in grid:
        for w in row:
            if w is None:
                continue
            toks = re.findall(r"[a-z]+", w.lower())
            cells.append(toks if toks else None)
    tot = 0.0
    cnt = 0
    for c1, c2 in zip(cells, cells[1:]):
        if not c1 or not c2:
            continue
        tot += logp(c1[-1], c2[0])
        cnt += 1
    return tot / max(1, cnt)


def main():
    check = "--check" in sys.argv
    logp = build_word_bigram_lm()
    toks = _d.load_tokens("657753670")
    body = toks[1:]
    chunks = [body[0:14], body[14:28], body[28:42], body[42:56], body[56:69] + [None]]

    scored = []
    for perm in itertools.permutations([1, 2, 3, 4, 5]):
        for dirs in itertools.product(("up", "down"), repeat=5):
            rt = list(zip(dirs, perm))
            sc = score_grid(decode_candidate(chunks, rt), logp)
            scored.append((sc, rt))
    scored.sort(reverse=True)

    true_route = _d.ROUTE
    mirror_route = [("down" if d == "up" else "up", c) for d, c in true_route]
    rank_true = next(i + 1 for i, (_, r) in enumerate(scored) if r == true_route)
    rank_mirror = next(i + 1 for i, (_, r) in enumerate(scored) if r == mirror_route)
    vals = [s for s, _ in scored]
    mu = sum(vals) / len(vals)
    sd = math.sqrt(sum((x - mu) ** 2 for x in vals) / len(vals))
    sc_true = next(s for s, r in scored if r == true_route)
    z_true = (sc_true - mu) / sd

    print(f"Exhaustive 5-column search (3,840 routes, raw ciphertext only, en-gutenberg word bigrams):")
    print(f"  true route   {true_route}: rank {rank_true}/3840, score={sc_true:.4f}, z={z_true:.2f}")
    print(f"  row-mirror   {mirror_route}: rank {rank_mirror}/3840, score={scored[rank_mirror-1][0]:.4f}")
    print(f"  next non-mirror route: rank 3/3840, score={scored[2][0]:.4f}, route={scored[2][1]}")

    if check:
        assert {tuple(scored[0][1]), tuple(scored[1][1])} == {tuple(true_route), tuple(mirror_route)}, (
            f"expected true route and its vertical row-mirror at ranks 1-2, got {rank_true} and {rank_mirror}"
        )
        print("OK: exhaustive raw-ciphertext LM search places the Africa column order and relative directions #1 of 1,920 mirror-classes (ranks 1-2 of 3,840; vertical orientation fixed by opening address and closing signature)")


if __name__ == "__main__":
    main()
