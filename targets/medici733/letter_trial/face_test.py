"""Fit image alternatives on one face and score identical windows on the other."""
import argparse
import csv
import hashlib
import itertools
import subprocess
import tempfile
from collections import Counter
from pathlib import Path
from statistics import mean, pstdev

from bridge import HERE, control_734, evaluate, fit, marginal_model, normalize, transcription, write_model
from joint_shapes import TRIALS


def read_trials(path):
    original = list(transcription())
    with path.open(encoding="utf8") as f:
        other = list(csv.reader(f, delimiter="\t"))
    edits = {}
    for a, b in zip(original, other, strict=True):
        assert a[:5] == tuple(b[:5])
        if a[5] != b[5]:
            edits[a[2]] = b[5]
    expected = {p: family for group in TRIALS.values() for p, family in group.items()}
    assert edits == {**expected, "r18.30": "r10.17"}

    def split(rows):
        return [[r[5] for r in line] for _, line in itertools.groupby(rows, key=lambda r: tuple(r[:2]))]

    base, trial = split(original), split(other)
    assert len(base) == len(trial) == 38
    additions = [[x if x != "?" else y for x, y in zip(a, b, strict=True)]
                 for a, b in zip(base, trial, strict=True)]
    return base, additions, trial


def vocab(lines):
    return {s for row in lines for s in row if s != "?"}


def compare(folder, label, fits, test, args, gold=None):
    shared = set.intersection(*(vocab(train) for train in fits.values()))
    visible = [p for row in test for p in row if p != "?"]
    evidence = {}
    print(label, len(visible), "visible,", sum(p in shared for p in visible), "shared", flush=True)
    for name, train in fits.items():
        scores, hits = [], []
        votes = {p: Counter() for p in set(visible) & shared}
        for seed in range(args.batches):
            head, key = fit(folder, train + test, len(train), True, args.runs, seed)
            full, size = evaluate(folder, test, key)
            assert size == int(head.split()[2]) and abs(full - float(head.split()[1])) < 1e-5
            common = {p: key[p] for p in shared}
            score, windows = evaluate(folder, test, common)
            scores.append(score)
            if gold:
                hits.append(sum(common.get(p) == normalize(gold[p]) for p in visible))
            for p in votes:
                votes[p][common[p]] += 1
        unanimous = {p: next(iter(c)) for p, c in votes.items() if len(c) == 1}
        stable = [p for p in visible if p in unanimous]
        evidence[name] = windows
        print(name, "windows", windows, "log mean/sd", round(mean(scores), 5),
              round(pstdev(scores), 5), "unanimous", len(stable),
              "strongest votes", max(max(c.values()) for c in votes.values()), flush=True)
        if gold:
            print("correct mean", mean(hits), "unanimous correct",
                  sum(unanimous[p] == normalize(gold[p]) for p in stable), flush=True)
    assert len(set(evidence.values())) == 1


def checks(folder, args, base, trial, damaged, restored, gold):
    # Use both other signs with training counts within one of the restored sign.
    training = Counter(itertools.chain.from_iterable(damaged[:6]))
    alternatives = sorted(p for p in training if p not in {"?", "U"}
                          and abs(training[p] - training["U"]) <= 1)
    assert alternatives == ["A", "M"]
    wrong = {}
    for p in alternatives:
        wrong[p] = [[p if a != b else a for a, b in zip(before, after, strict=True)]
                    for before, after in zip(damaged[:6], restored[:6], strict=True)]
    compare(folder, "734 wrong sign", wrong, damaged[6:], args, gold)

    # Keep the optimizer's vocabulary fixed by excluding the new two-sign family.
    fixed = [["?" if p == "r21.20" else p for p in row] for row in trial[:23]]
    assert vocab(fixed) == vocab(base[:23])
    compare(folder, "733 recto training", {"no new family": fixed}, base[23:], args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("six", type=Path)
    parser.add_argument("--batches", type=int, default=20)
    parser.add_argument("--runs", type=int, default=60)
    args = parser.parse_args()
    assert args.batches >= 2 and args.runs >= 1
    assert hashlib.sha256(args.book.read_bytes()).hexdigest() == "b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61"
    base, additions, trial = read_trials(args.six)
    control, gold = control_734()

    def mask(rows):
        signs = itertools.chain.from_iterable(rows)
        return [[p if next(signs) != "?" else "?" for p in row] for row in control]

    damaged, restored = mask(base), mask(trial)
    print("734 training changes", [(i, b) for i, (a, b) in enumerate(zip(
        itertools.chain.from_iterable(damaged[:6]), itertools.chain.from_iterable(restored[:6])
    ), 1) if a != b], flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        write_model(args.book.read_text(encoding="utf8"), folder / "model")
        marginal_model(folder)
        subprocess.run(["c++", "-O3", "-std=c++17", HERE / "fit.cpp", "-o", folder / "fit"], check=True)
        checks(folder, args, base, trial, damaged, restored, gold)
        compare(folder, "734", {"base": damaged[:6], "restored": restored[:6]},
                damaged[6:], args, gold)
        compare(folder, "733 recto training", {"base": base[:23], "add": additions[:23],
                "six": trial[:23]}, base[23:], args)
        # Exchange the two proposed verso labels, preserving their frequencies.
        labels = ["r17.6", "r7.33"]
        variants = {"base": base[23:], "six": trial[23:]}
        for name, replacements in [("v7.19", [labels[0], "?"]), ("v10.25", ["?", labels[1]]),
                                   ("swapped", labels[::-1])]:
            change = dict(zip(labels, replacements))
            variants[name] = [[a if a == b else change[b] for a, b in zip(x, y, strict=True)]
                              for x, y in zip(base[23:], trial[23:], strict=True)]
        assert Counter(itertools.chain.from_iterable(variants["swapped"])) == Counter(
            itertools.chain.from_iterable(variants["six"]))
        compare(folder, "733 verso training", variants, base[:23], args)


if __name__ == "__main__":
    main()
