#!/usr/bin/env python3
"""Ciphertext-only recovery and shuffle null test for the 10-column HIJODEPUTA transposition.

Trains a Spanish letter bigram model strictly on an unrelated telegram (Gaxiola no. 382 in
targets/gaxiola1921/decryption/gaxiola_no382_1921-03-21.txt, using no text from nos. 2-4 and
none of the contemporary minutas), then hill-climbs 10-column permutations from 30 random starts
on all six transmissions of nos. 2-4. Also runs the same hill-climb on 20 letter-shuffled copies.
"""
import math
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402


def load_training_stream():
    p = HERE.parent / "gaxiola1921/decryption/gaxiola_no382_1921-03-21.txt"
    lines = [l.strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return "".join(lines).replace("X", "")


def build_bigram_scorer(train: str):
    alpha = sorted(set(train) | set("ABCDEFGHIJKLMNOPQRSTUVWXYZ?"))
    bg = Counter(zip(train, train[1:]))
    un = Counter(train)
    v = len(alpha)

    def lp(a, b):
        return math.log((bg[(a, b)] + 0.1) / (un[a] + 0.1 * v))

    return lp


def dec_order(groups, order):
    n = len(order)
    out = []
    for s in range(0, len(groups) - n + 1, n):
        cols = groups[s : s + n]
        for r in range(5):
            out.append("".join(cols[k - 1][r] if r < len(cols[k - 1]) else "?" for k in order))
    return "".join(out)


def score_order(groups, order, lp):
    t = dec_order(groups, order)
    return sum(lp(a, b) for a, b in zip(t, t[1:])) / len(t)


def hill_climb(groups, n, seed, lp):
    rnd = random.Random(seed)
    order = list(range(1, n + 1))
    rnd.shuffle(order)
    best = score_order(groups, order, lp)
    improved = True
    while improved:
        improved = False
        for i in range(n):
            for j in range(i + 1, n):
                cand = order[:]
                cand[i], cand[j] = cand[j], cand[i]
                sc = score_order(groups, cand, lp)
                if sc > best + 1e-9:
                    order, best, improved = cand, sc, True
        for shift in range(1, n):
            cand = order[shift:] + order[:shift]
            sc = score_order(groups, cand, lp)
            if sc > best + 1e-9:
                order, best, improved = cand, sc, True
    return best, order


def main():
    train = load_training_stream()
    lp = build_bigram_scorer(train)
    groups = []
    for _, f1, f2, _, _, _ in decode.DOCS:
        groups.extend(decode.load_groups(HERE / f1))
        groups.extend(decode.load_groups(HERE / f2))

    true_order = decode.load_order()
    true_score = score_order(groups, true_order, lp)
    print(f"Ciphertext: {len(groups)} five-letter groups across 6 transmissions (nos. 2-4)")
    print(f"HIJODEPUTA order {true_order}: score {true_score:.4f} log-prob/letter")

    climbs = sorted((hill_climb(groups, 10, seed, lp) for seed in range(30)), reverse=True)
    best_sc, best_ord = climbs[0]
    hits = sum(ord_ == true_order for _, ord_ in climbs)
    print(f"Best of 30 random starts: {best_sc:.4f} {best_ord} (matches HIJODEPUTA: {best_ord == true_order}; {hits}/30 starts reach exact key)")

    flat = [c for g in groups for c in g]
    rnd = random.Random(1921)
    null_scores = []
    for k in range(20):
        rnd.shuffle(flat)
        sg = ["".join(flat[i : i + 5]) for i in range(0, len(flat), 5)]
        null_scores.append(max(hill_climb(sg, 10, k * 7 + j, lp)[0] for j in range(3)))
    null_scores.sort()
    print(f"20 letter-shuffled controls (best of 3 climbs each): max {max(null_scores):.4f}, median {null_scores[len(null_scores)//2]:.4f}")
    assert best_ord == true_order, "Hill climb did not recover HIJODEPUTA!"
    assert true_score > max(null_scores) + 0.5, "Signal did not clear shuffled null!"


if __name__ == "__main__":
    main()
