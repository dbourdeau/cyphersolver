"""Reproduce the search. Pass the directory containing pg67676.txt and pg68444.txt."""
from pathlib import Path
import hashlib
import random
import re
import sys
import unicodedata

import numpy as np
import replay


def larra(directory):
    # Mariano José de Larra, Project Gutenberg 67676 and 68444. Each volume
    # starts a new sequence. Back off to shorter contexts with pseudocounts.
    counts = [np.zeros(26**k, dtype=np.int64) for k in range(1, 5)]
    for book in [67676, 68444]:
        s = (directory / f"pg{book}.txt").read_text(encoding="utf-8-sig")
        start = re.search(r"\*\*\* START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\n", s, re.I)
        end = re.search(r"\*\*\* END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", s, re.I)
        text = re.sub("[^a-z]", "", unicodedata.normalize("NFKD", s[start.end():end.start()].lower()))
        a = np.frombuffer(text.encode(), dtype=np.uint8).astype(np.int32) - 97
        for k, row in enumerate(counts, 1):
            idx = np.zeros(len(a) - k + 1, dtype=np.int32)
            for j in range(k):
                idx = idx * 26 + a[j:j+len(idx)]
            row += np.bincount(idx, minlength=len(row))
    p = (counts[0] + 1) / (counts[0].sum() + 26)
    levels = [p]
    for k, weight in enumerate([16., 12., 8.], 1):
        x = counts[k].reshape(-1, 26)
        back = np.tile(p.reshape(-1, 26), (26, 1))
        p = ((x + weight * back) / (x.sum(axis=1, keepdims=True) + weight)).ravel()
        levels.append(p)
    lm = {k: np.log(.85 * p + .15 / 26).astype("<f4") for k, p in enumerate(levels, 1)}
    assert hashlib.sha256(lm[4].tobytes()).hexdigest() == "0c873e260b00290d49a5555fb67dd921c6da17c836cf797a438fe84ca7006496"
    return lm


def scores(groups):
    # Each term depends only on the bands represented in its context.
    # Sum terms of the same shape before broadcasting to the full key space.
    heads = np.ogrid[:26, :26, :26, :26]
    parts = {}
    window = []
    for g in groups:
        b, off = divmod((int(g) - 1) % 100, 26)
        window = window[-3:] + [(heads[b] + off) % 26]
        idx = 0
        for letter in window:
            idx = idx * 26 + letter
        if idx.shape not in parts:
            parts[idx.shape] = np.zeros(idx.shape)
        parts[idx.shape] += lm[len(window)][idx]
    return sum(parts.values())


def key_name(i):
    return "".join(chr(65 + n) for n in np.unravel_index(i, (26,)*4))


if __name__ == "__main__":
    lm = larra(Path(sys.argv[1]))
    a, b = [s.split() for s in replay.BLOCKS]
    first, second = scores(a), scores(b)
    i = first.argmax()
    assert key_name(i) == key_name((first + second).argmax()) == "YUQW"
    assert key_name(second.argmax()) == "YUQZ"
    assert np.sum(second > second.flat[i]) == 25
    assert np.sum(second.reshape(-1, 26)[i // 26] > second.flat[i]) == 25
    print("First run and both runs: YUQW. Second run: YUQZ, YUQW ranks 26 of", second.size)
    assert b[8] == "84"
    masked = scores(b[:8]) + scores(b[9:])
    assert masked.size == 26**3 and np.count_nonzero(masked == masked.max()) == 1
    assert key_name(masked.argmax() * 26)[:3] == "YUQ"
    print("Diagnostic with a break in place of 84: YUQ first of", masked.size)
    if "--refit" in sys.argv:
        rng = random.Random(6705)
        actual = (first.max()/len(a), second.flat[i]/len(b), second.max()/len(b))
        trials = []
        for _ in range(99):
            x, y = scores(rng.sample(a, len(a))), scores(rng.sample(b, len(b)))
            trials.append((x.max()/len(a), y.flat[x.argmax()]/len(b), y.max()/len(b)))
        for real, null in zip(actual, zip(*trials)):
            print("Real / best shuffle / ties or wins:", real, max(null), sum(v >= real for v in null))
            assert max(null) < real
