"""Test a common five-vowel interpretation of marks, without assigning base values."""
import argparse
import csv
import hashlib
import itertools
import random
import re
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
VOWELS = "aeiou"
MARKS = ("bar_above", "dots_above", "dots_below", "curl", "seven")
PERMS = np.array(list(itertools.permutations(range(5))))
BOOK_SHA = "b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61"


def table(path):
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def language(book):
    source = re.split(r"\*\*\* (?:START|END) OF .*?\*\*\*", book, flags=re.I)[1]
    source = unicodedata.normalize("NFKD", source[source.index("La favola"):].lower())
    source = "".join(c for c in source if not unicodedata.combining(c))
    consonants = "bcdfghlmnpqrstvz"
    # Every overlapping consonant-vowel pair within words; preserve written v.
    pairs = Counter(a + b for a, b in zip(source, source[1:]) if a in consonants and b in VOWELS)
    return np.array([[pairs[c + v] + 1 for v in VOWELS] for c in consonants], dtype=float)


def pandolfini(doc):
    filename = TARGET.parent / "pandolfini1514" / f"transcription_{doc}.txt"
    rows = Counter()
    for line in filename.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^[A-Z][0-9]+:", line):
            continue
        for token in line.split()[1:]:
            match = re.fullmatch(r"([^\W_]+)\^([1-5])", token)
            if match:
                base, mark = match.groups()
                rows[base, int(mark) - 1] += 1
    return rows


def medici(join_ticks):
    components = {row["exemplar"]: (row["base"], row["mark"]) for row in table(HERE / "components.tsv")}
    assert set(components) == {r["exemplar"] for r in table(TARGET / "concordance.tsv")}
    index = {}
    for exemplar, (base, mark) in components.items():
        if join_ticks:
            mark = {"ticks_above": "dots_above", "ticks_below": "dots_below"}.get(mark, mark)
        if mark in MARKS:
            index[exemplar] = (base, MARKS.index(mark))
    faces = {"r": Counter(), "v": Counter()}
    for row in table(TARGET / "transliteration.tsv"):
        faces[row["face"]].update(index[p] for p in row["signs"].split() if p in index)
    return faces["r"], faces["v"], set(index.values())


def normalize(logs, axis):
    shifted = np.exp(logs - np.max(logs, axis=axis, keepdims=True))
    return shifted / shifted.sum(axis=axis, keepdims=True)


def logsum(logs, axis):
    maximum = np.max(logs, axis=axis, keepdims=True)
    return np.squeeze(maximum + np.log(np.exp(logs - maximum).sum(axis=axis, keepdims=True)), axis=axis)


def fit(source, train, test, available, scramble=None):
    # Axis order: candidate vowel permutation, unknown consonant, visible mark.
    pi = source.sum(axis=1) / source.sum()
    evidence = []
    predictions = []
    heldout = []
    base_count = 0
    for base in sorted({b for b, _ in train}):
        marks = sorted(m for m in range(5) if available is None or (base, m) in available)
        if len(marks) < 2:
            continue
        a = np.array([train[base, m] for m in marks])
        b = np.array([test[base, m] for m in marks])
        if not a.sum():
            continue
        if scramble is not None:
            # Relabel within this base only, consistently on both faces.
            rotation = list(range(len(marks)))
            scramble.shuffle(rotation)
            a, b = a[rotation], b[rotation]
        base_count += 1
        counts = source[:, PERMS[:, marks]].transpose(1, 0, 2)
        probs = counts / counts.sum(axis=2, keepdims=True)
        scores = np.log(pi) + (np.log(probs) * a).sum(axis=2)
        evidence.append(logsum(scores, 1))
        predictions.append((normalize(scores, 1)[:, :, None] * probs).sum(axis=1))
        heldout.append(b)
    evidence = np.array(evidence)
    joint = evidence.sum(axis=0)
    common = normalize(joint, 0)
    separate = normalize(evidence, 1)
    shared_score = separate_score = 0.
    for i, (p, obs) in enumerate(zip(predictions, heldout)):
        shared_score += np.dot(obs, np.log(common @ p))
        separate_score += np.dot(obs, np.log(separate[i] @ p))
    return joint, common, shared_score, separate_score, sum(x.sum() for x in heldout), base_count


def report(label, source, train, test, available, gold=None):
    joint, posterior, shared, separate, n, bases = fit(source, train, test, available)
    i = int(np.argmax(joint))
    candidate = "".join(VOWELS[j] for j in PERMS[i])
    print(f"{label}: {bases} train bases, {n} held-out marks, best {candidate} "
          f"(posterior {posterior[i]:.3f}), common {shared/n:.4f}, independent {separate/n:.4f}")
    if gold:
        k = next(i for i, row in enumerate(PERMS) if "".join(VOWELS[j] for j in row) == gold)
        print(f"  external key ranks {1 + sum(joint > joint[k])}/120")
    rng = random.Random(733)
    deltas = []
    for _ in range(199):
        _, _, s, t, _, _ = fit(source, train, test, available, rng)
        deltas.append((s - t) / n)
    p = (1 + sum(d >= (shared - separate) / n for d in deltas)) / (1 + len(deltas))
    print(f"  common gain {(shared-separate)/n:+.4f}, independently relabelled median "
          f"{np.median(deltas):+.4f}, one-sided randomization p={p:.3f}")


def matched_simulation(source, recto, verso, available):
    # Use the observed per-face base totals and inventory. Generate fresh marks.
    # The same sampled consonant and global permutation apply to both faces.
    rng = np.random.default_rng(733)
    hits = np.zeros(2, dtype=int)
    positive = np.zeros(2, dtype=int)
    ranks = [[], []]
    for _ in range(300):
        key = rng.integers(len(PERMS))
        faces = [Counter(), Counter()]
        weights = source.sum(axis=1)
        for base in sorted({base for base, _ in available}):
            marks = sorted(m for b, m in available if b == base)
            consonant = rng.choice(len(source), p=weights / weights.sum())
            probs = source[consonant, PERMS[key, marks]]
            for original, simulated in zip((recto, verso), faces):
                total = sum(original[base, m] for m in marks)
                draws = rng.multinomial(total, probs / probs.sum())
                simulated.update({(base, m): int(k) for m, k in zip(marks, draws) if k})
        for i, (train, test) in enumerate((faces, faces[::-1])):
            joint, _, shared, separate, _, _ = fit(source, train, test, available)
            rank = 1 + (joint > joint[key]).sum()
            ranks[i].append(rank)
            hits[i] += rank == 1
            positive[i] += shared > separate
    for i, name in enumerate(("recto", "verso")):
        print(f"  300 model-generated facsimiles, fit {name}: true key ranked first "
              f"{hits[i]}/300, median rank {np.median(ranks[i]):g}, common gain positive {positive[i]}/300")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    args = parser.parse_args()
    if hashlib.sha256(args.book.read_bytes()).hexdigest() != BOOK_SHA:
        raise ValueError("Expected the ebook 56498 edition specified in LETTER-TESTS.md")
    source = language(args.book.read_text(encoding="utf-8"))
    first, second = pandolfini(307), pandolfini(309)
    report("Pandolfini 307 -> 309", source, first, second, None, "uoiea")
    report("Pandolfini 309 -> 307", source, second, first, None, "uoiea")
    for join_ticks in (False, True):
        recto, verso, available = medici(join_ticks)
        suffix = "including paired ticks" if join_ticks else "excluding paired ticks"
        report("733 recto -> verso, " + suffix, source, recto, verso, available)
        report("733 verso -> recto, " + suffix, source, verso, recto, available)
        matched_simulation(source, recto, verso, available)


if __name__ == "__main__":
    main()
