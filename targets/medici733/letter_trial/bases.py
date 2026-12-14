"""Fit one letter per base shape. Test the same key against within-row permutations."""
import argparse
import hashlib
import itertools
import random
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import numpy as np

from run import ALPHABET, HERE, TARGET, write_model

sys.path.insert(0, str(TARGET))
from sign_stream import components, read, stream


def manuscript():
    mask = set()
    for file in ("passages.tsv", "further-passages.tsv"):
        for r in read(file):
            mask.update(f"{r['face']}{r['line']}.{i}" for i in
                        range(int(r["first_position"]), int(r["last_position"]) + 1))
    centers = {(r["face"], r["line"], r["x"]): r["position"] for r in read("signs.tsv")
               if r["surface"] == "candidate"}
    for r in read("repeats.tsv"):
        for x in r["x_centers"].split():
            pos = centers[r["face"], r["line"], x]
            mask.add(f"{r['face']}{r['line']}.{pos}")
    faces = {"r": [], "v": []}
    for (face, _), row in stream(True).items():
        faces[face].append([e if ref not in mask else "?" for ref, e in row])
    return faces


def fit(folder, rows, cut):
    vocab = sorted({base for row in rows for base in row if base != "?"})
    ids = {label: str(i) for i, label in enumerate(vocab)}
    cells = [" ".join(ids.get(p, "-1") for p in row) for row in rows]
    inp = folder / "input"
    inp.write_text("\n".join([" ".join(vocab), *cells]) + "\n", encoding="utf-8")
    out = subprocess.check_output([str(folder / "fit"), str(folder / "model"), str(inp),
                                   str(cut), "60", "60000"], text=True)
    return {base: ALPHABET.index(letter) for base, letter, freq in
            (line.split() for line in out.splitlines()[1:]) if int(freq)}


def score_seq(rows, model, rng=None):
    total, size = 0., 0
    radix = len(ALPHABET)
    for row in rows:
        present = [p for p in row if p >= 0]
        if rng is not None:
            rng.shuffle(present)
        values = iter(present)
        index, n = 0, 0
        for token in row:
            if token < 0:
                index, n = 0, 0
                continue
            index = (index * radix + next(values)) % (radix ** 4)
            n = min(n + 1, 4)
            total += model[n - 1][index]
            size += 1
    return total / size, size


def project(rows, group):
    return [[group.get(p, "?") for p in row] for row in rows]


def test_groups(folder, faces, groups, model, scored):
    # An occurrence scores only if its complete sign occurred on the fitting face.
    # This fixes every scored position across the real and all relabelled groupings.
    scores = []
    for a, b in (("r", "v"), ("v", "r")):
        train = project(faces[a], groups)
        test = project(scored[b], groups)
        key = fit(folder, train + test, len(train))
        values = [[key.get(shape, -1) for shape in row] for row in test]
        scores.append(score_seq(values, model)[0])
    return scores


def grouped_controls(folder, faces, parts, model, count):
    freq = Counter(p for rows in faces.values() for row in rows for p in row if p != "?")
    ranked = sorted(freq, key=lambda p: (-freq[p], p))
    scored = {}
    for a, b in (("r", "v"), ("v", "r")):
        train_forms = {p for row in faces[a] for p in row}
        scored[b] = [[p if p in train_forms else "?" for p in row] for row in faces[b]]
    real = test_groups(folder, faces, parts, model, scored)
    rng = random.Random(733)
    random_scores = []
    for _ in range(count):
        shuffled = {}
        for i in range(0, len(ranked), 10):
            band = ranked[i:i + 10]
            labels = [parts[p] for p in band]
            rng.shuffle(labels)
            shuffled.update(zip(band, labels))
        random_scores.append(test_groups(folder, faces, shuffled, model, scored))
    for i, face in enumerate(("r", "v")):
        controls = [x[i] for x in random_scores]
        rank = 1 + sum(x >= real[i] for x in controls)
        print(f"Fit {face}, fixed test positions: real {real[i]:.3f}, shuffled grouping "
              f"median {np.median(controls):.3f}, rank {rank}/{count + 1}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("--group-controls", type=int, default=0,
                        help="refit this many frequency-banded random groupings")
    args = parser.parse_args()
    if hashlib.sha256(args.book.read_bytes()).hexdigest() != "b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61":
        parser.error("Expected the ebook 56498 edition specified in LETTER-TESTS.md")
    forms = manuscript()
    parts = {label: base for label, (base, _) in components().items()}
    faces = {f: project(rows, parts) for f, rows in forms.items()}
    radix = len(ALPHABET)
    cuts = list(itertools.accumulate(radix ** n for n in range(1, 4)))
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        write_model(args.book.read_text(encoding="utf-8"), folder / "model")
        model = np.split(np.fromfile(folder / "model", dtype="float32").astype(float), cuts)
        subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / "fit.cpp"),
                        "-o", str(folder / "fit")], check=True)
        keys = []
        for a, b in (("r", "v"), ("v", "r")):
            key = fit(folder, faces[a] + faces[b], len(faces[a]))
            keys.append(key)
            test = [[key.get(shape, -1) for shape in row] for row in faces[b]]
            observed, n = score_seq(test, model)
            rng = random.Random(733)
            null = [score_seq(test, model, rng)[0] for _ in range(999)]
            p = (1 + sum(s >= observed for s in null)) / (1 + len(null))
            print(f"{a} -> {b}: {n} scored positions, observed {observed:.3f}, "
                  f"within-row shuffled mean {np.mean(null):.3f}, p {p:.3f}")
        shared = set(keys[0]).intersection(keys[1])
        same = sum(keys[0][base] == keys[1][base] for base in shared)
        print(f"Independent fits agree on {same}/{len(shared)} shared base assignments.")
        if args.group_controls > 0:
            grouped_controls(folder, forms, parts, model, args.group_controls)


if __name__ == "__main__":
    main()
