#!/usr/bin/env python3
"""Whole-ciphertext controls for chicherin1919no43 (catalogue 12151) using the Stomoniakov Wikipedia 4-gram model."""
import random
import statistics
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay import decrypt, load_stream

sys.path.insert(0, str(HERE.parent / "stomoniakov1921"))
from verify_stomoniakov import build_kn_probs, load_frozen_wikipedia, translit_1921


def lp4(text: str, log_prob) -> float:
    norm = text.replace("w", "v").replace("x", "?")
    x = np.frombuffer(norm.encode("ascii"), dtype=np.uint8).astype(int) - 97
    a, b, c, d = x[:-3], x[1:-2], x[2:-1], x[3:]
    mask = (a >= 0) & (b >= 0) & (c >= 0) & (d >= 0)
    indices = ((a[mask] * 26 + b[mask]) * 26 + c[mask]) * 26 + d[mask]
    return float(log_prob[indices].mean())


def main():
    import json

    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    ct = load_stream(HERE / "ciphertext.txt")
    order = key["order"]

    corpus = load_frozen_wikipedia()
    held_out = translit_1921(corpus[int(0.6 * len(corpus)) :], seed=1900, with_punct=False)
    _, probs = build_kn_probs(held_out, 4)
    log_prob = np.log(np.maximum(probs[4], 1e-12)).ravel()

    actual = lp4(decrypt(ct, order), log_prob)
    rng = random.Random(12151)
    rand_scores = []
    for _ in range(2000):
        perm = order.copy()
        rng.shuffle(perm)
        rand_scores.append(lp4(decrypt(ct, perm), log_prob))
    mu = statistics.mean(rand_scores)
    sd = statistics.pstdev(rand_scores)
    assert actual > max(rand_scores)

    swapped_tail = order.copy()
    swapped_tail[21], swapped_tail[22] = swapped_tail[22], swapped_tail[21]
    assert decrypt(ct, swapped_tail) == decrypt(ct, order)

    non_tail_swaps = []
    for i, j in combinations(range(len(order)), 2):
        if {i, j} == {21, 22}:
            continue
        p = order.copy()
        p[i], p[j] = p[j], p[i]
        non_tail_swaps.append((lp4(decrypt(ct, p), log_prob), (i, j)))
    best_swap_sc, best_pair = max(non_tail_swaps)
    better = sum(sc > actual for sc, _ in non_tail_swaps)
    print(
        f"20368: 368 cells ({ct.count('?')} unknown), key score {actual:.4f}, "
        f"z {(actual - mu) / sd:.2f} vs 2,000 random orders (best random {max(rand_scores):.4f}), "
        f"non-tail swaps better: {better}/{len(non_tail_swaps)} (best swap {best_swap_sc:.4f} at {best_pair}), "
        f"tail swap (21<->22) exact zero-loss invariant."
    )


if __name__ == "__main__":
    main()
