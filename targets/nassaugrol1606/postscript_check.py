"""Compare the long run on P05 with words and continuous text in the DTA."""

from collections import Counter
import random
import sys

import numpy as np

from opening_check import allowed
from replay_frame04 import DIRECTORY, read_tsv

sys.path.insert(0, str(DIRECTORY.parent.parent))
from lang import lm, corpora


def costs(tokens, dots):
    table = np.ones((len(tokens), 256), dtype=np.uint8)
    for i, token in enumerate(tokens):
        for ch in allowed(token, dots):
            table[i, ord(ch)] = 0
    return table


def scan(text, table):
    # One comparison per possible starting position, with no word boundary constraint.
    x = np.frombuffer(text.encode("ascii"), dtype=np.uint8)
    count = len(x) - len(table) + 1
    scores = np.zeros(count, dtype=np.uint8)
    for i, row in enumerate(table):
        scores += row[x[i : i + count]]
    best = int(scores.min())
    bins = np.flatnonzero(np.bincount(scores))
    print("lowest two costs", bins[:2].tolist())
    starts = np.flatnonzero(scores == best)
    hits = Counter(text[i : i + len(table)] for i in starts)
    print(
        "continuous",
        count,
        "best",
        best,
        "locations",
        len(starts),
        "types",
        len(hits),
        hits.most_common(5),
    )


def compare(pool, table):
    x = np.frombuffer("".join(pool).encode("ascii"), dtype=np.uint8).reshape(
        len(pool), -1
    )
    scores = table[np.arange(len(table)), x].sum(axis=1)
    bins = sorted(set(scores))[:2]
    print(
        len(pool),
        "types",
        [
            (
                int(score),
                int((scores == score).sum()),
                [pool[j] for j in np.flatnonzero(scores == score)[:3]],
            )
            for score in bins
        ],
    )
    return x, scores


def controls(x, table):
    rng = random.Random(1606)
    seen = Counter()
    for _ in range(1000):
        order = rng.sample(range(len(table)), len(table))
        seen[int(table[order, x].sum(axis=1).min())] += 1
    print("shuffled minima", sorted(seen.items()))


def positive_control(samples, prefixes):
    # Three checked five-letter groups, concatenated for length only.
    truth = "meinereisemeine"
    original = " ".join(row["signs"] for row in samples[:3]).split()
    # Match the candidate's two shape differences and two dot differences.
    trial = [
        s[0] + ("?" if mask.endswith("?") else s[1])
        for s, mask in zip(original, samples[64]["signs"].split())
    ]
    for i in (2, 9):
        trial[i] = "┐?"
    for i in (4, 13):
        trial[i] = trial[i][0] + str(1 - int(trial[i][1]))
    pool = sorted(set(prefixes) | {truth})
    x = np.frombuffer("".join(pool).encode("ascii"), dtype=np.uint8).reshape(
        len(pool), -1
    )
    for dots in (False, True):
        for sequence in (original, trial):
            table = costs(sequence, dots)
            scores = table[np.arange(len(table)), x].sum(axis=1)
            error = scores[pool.index(truth)]
            assert error == (0 if sequence == original else 4 if dots else 2)
            print(
                "control",
                truth,
                "dots",
                dots,
                "cost",
                error,
                "better",
                int((scores < error).sum()),
                "tied including truth",
                int((scores == error).sum()),
            )


def main():
    samples = read_tsv("frame04-samples.tsv")
    tokens = samples[64]["signs"].split()
    n = len(tokens)
    assert n == 15
    registry, _ = lm.registry()
    text = lm.norm(corpora.text(registry["de-1500s"]["sources"]), "early").replace(
        "u", "v"
    )
    long = sorted({w for w in text.split() if len(w) >= n})
    prefixes = sorted({w[:n] for w in long})
    whole = [w for w in long if len(w) == n]
    stream = text.replace(" ", "")
    positive_control(samples, prefixes)
    later = (
        lm.norm(corpora.text(["de-dta-1630-1670"]), "early")
        .replace("u", "v")
        .replace(" ", "")
    )
    for dots in (False, True):
        print("recorded dots" if dots else "outlines")
        table = costs(tokens, dots)
        compare(whole, table)
        x, scores = compare(prefixes, table)
        best = prefixes[int(scores.argmin())]
        print("sources", [w for w in long if w.startswith(best)][:5])
        print(
            "disagreements",
            [
                (i + 1, t, c)
                for i, (t, c) in enumerate(zip(tokens, best))
                if table[i, ord(c)]
            ],
        )
        pool_index = prefixes.index(best)
        missing = table[np.arange(n), x]
        wins = 0
        for j in range(n):
            reduced = scores - missing[:, j]
            wins += int(
                reduced.min() == reduced[pool_index]
                and (reduced == reduced.min()).sum() == 1
            )
        print("unique winner after one position omitted", wins, "of", n)
        controls(x, table)
        scan(stream, table)
        print("later comparison")
        scan(later, table)


if __name__ == "__main__":
    main()
