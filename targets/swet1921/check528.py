"""Repeat the conditional order and single-drop comparison for 528."""
from collections import defaultdict

import numpy as np

from indicators import score_table
from replay import WIRES, groups


def fields():
    g = groups("528")[1:]
    assert g[99:101] == ["47405", "47407"]
    return [s[:2] + s[3:] if i < 10 else s for i, s in enumerate(g)
            if i not in (len(g) - 3, len(g) - 2)]


def shuffle(data, rng):
    bins = defaultdict(list)
    for i in range(1, len(data) - 1):
        if data[i - 1] != data[i] != data[i + 1]:
            bins[len(data[i]), tuple(c == "?" for c in data[i])].append(i)
    repeats = [x == y for x, y in zip(data, data[1:])]
    while True:
        copy = data[:]
        for ix in bins.values():
            if len(ix) > 1:
                for dst, src in zip(ix, rng.permutation(ix)):
                    copy[dst] = data[src]
        if [x == y for x, y in zip(copy, copy[1:])] == repeats:
            return copy


def swap(order, x, y):
    return [y if c == x else x if c == y else c for c in order]


def main():
    final = WIRES["528"]["order"]
    first = swap(final, 1, 0)
    orders = [swap(first, 17, 23), first, final, swap(final, 25, 24)]
    data = fields()
    rng = np.random.default_rng(2026121499)
    model = score_table()
    v = np.arange(770)
    cuts = list(range(40, 756, 5))
    retained = np.array([v[(v < i) | (v >= i + 5)][:764] for i in cuts])
    indices = [retained[:, np.argsort([i for c in p for i in range(c, 764, 28)])] for p in orders]
    maxima = []
    for trial in range(500):
        chars = "".join(shuffle(data, rng) if trial else data)
        digits = np.array([int(c) if c.isdigit() else 10 for c in chars], dtype=np.int16)
        scores = []
        for stage, ix in enumerate(indices):
            stream = digits[ix]
            x, y = stream[:, ::2], stream[:, 1::2]
            signs = np.where(np.maximum(x, y) == 10, 100, x * 10 + y)
            z = np.pad(signs, ((0, 0), (2, 0)), constant_values=100)
            means = model[z[:, :-2], z[:, 1:-1], z[:, 2:]].mean(axis=1, dtype=np.float64)
            best = int(means.argmax())
            scores.append(means[best])
            if trial == 0:
                edit = f"D{cuts[best] // 5 + 4}"
                print(stage, edit, round(means[best], 6))
                if stage == 2:
                    assert edit == WIRES["528"]["edits"]
                    assert abs(means[best] - float(WIRES["528"]["test"]["mean"])) < 1e-8
        maxima.append(max(scores))
    hits = sum(s >= maxima[0] for s in maxima[1:])
    assert hits == 0 and round(max(maxima[1:]), 6) == -1.411557
    print(f"{hits}/499 reached {maxima[0]:.6f}, best shuffled {max(maxima[1:]):.6f}")


if __name__ == "__main__":
    main()
