"""Test Italian character prediction across unknown signs in Medici 733."""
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

from run import ALPHABET, HERE, TARGET, control_734, normalize, shuffled, synthetic, write_model

sys.path.insert(0, str(TARGET))
from last_line import transcription


def marginal_model(folder):
    raw = np.fromfile(folder / "model", dtype=np.float32)
    n = len(ALPHABET)
    joint = np.array(1.)
    with (folder / "bridge").open("wb") as f:
        for width in range(4):
            size = n ** (width+1)
            conditional = np.exp(raw[:size].astype(float)).reshape((n,)*(width+1))
            raw = raw[size:]
            # The conditional table gives a normalized joint distribution
            # when multiplied by the probability of the preceding letters.
            joint = joint[..., None] * conditional
            expanded = np.empty((n+1,)*width + (n,))
            for masked in itertools.product((False, True), repeat=width):
                axes = tuple(i for i, missing in enumerate(masked) if missing)
                cells = tuple(n if missing else slice(n) for missing in masked)
                mass = joint.sum(axis=axes)
                expanded[cells] = mass / mass.sum(axis=-1, keepdims=True)
            assert np.allclose(expanded.sum(axis=-1), 1)
            assert np.allclose(expanded[(slice(n),)*width], conditional)
            np.log(expanded).astype("float32").tofile(f)
    assert len(raw) == 0


def fit(folder, rows, cut, bridge, runs, seed):
    vocab = sorted({p for line in rows for p in line if p != "?"})
    if seed:
        random.Random(seed).shuffle(vocab)
    ids = {p: str(i) for i, p in enumerate(vocab)}
    lines = [" ".join(vocab)] + [" ".join(ids.get(p, "-1") for p in row) for row in rows]
    path = folder / "input"
    path.write_text("\n".join(lines)+"\n")
    cmd = [folder / "fit", folder / ("bridge" if bridge else "model"), path,
           str(cut), str(runs), "60000"] + (["--bridge"] if bridge else [])
    head, *key = subprocess.check_output(cmd, text=True).splitlines()
    return head, {p: c for p, c, freq in map(str.split, key) if int(freq)}


def evaluate(folder, rows, key):
    # Score both fitted keys on identical windows under the marginal model.
    n = len(ALPHABET)
    model = np.fromfile(folder / "bridge", dtype=np.float32)
    table = []
    for width in range(4):
        size = n*(n+1)**width
        table.append(model[:size].reshape((n+1,)*width + (n,)))
        model = model[size:]
    scores = []
    for line in rows:
        for i, p in enumerate(line):
            window = line[max(0, i-3):i+1]
            if p == "?" or any(x != "?" and x not in key for x in window):
                continue
            index = tuple(n if x == "?" else ALPHABET.index(key[x]) for x in window)
            scores.append(float(table[len(window)-1][index]))
    return sum(scores)/len(scores), len(scores)


def trial(folder, name, rows, cut, gold, args):
    truth = [p for row in rows[cut:] for p in row if p != "?"]
    for flag in (False, True):
        results = []
        votes = {p: Counter() for p in truth}
        for seed in range(args.batches):
            head, key = fit(folder, rows, cut, flag, args.runs, seed)
            mean, size = evaluate(folder, rows[cut:], key)
            if flag:
                assert size == int(head.split()[2]) and abs(mean-float(head.split()[1])) < 1e-5
            correct = sum(key.get(p) == normalize(gold[p]) for p in truth) if gold else 0
            results.append((mean, correct))
            for p in votes:
                if p in key:
                    votes[p][key[p]] += 1
        means, counts = zip(*results)
        label = "bridge" if flag else "stop"
        print(name, label, "windows", size, "mean", round(float(np.mean(means)), 5),
              "scores", [round(x, 4) for x in means], flush=True)
        if gold:
            print("correct of", len(truth), counts, "average", np.mean(counts))
        stable = {p: next(iter(c)) for p, c in votes.items() if len(c) == 1}
        print("unanimous", sum(p in stable for p in truth),
              sum(stable.get(p) == normalize(gold[p]) for p in truth) if gold else "")
        if name == "733" and flag:
            for line in rows[cut:]:
                print("".join(key.get(p, "?") for p in line),
                      "".join(stable.get(p, "?") for p in line))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("--runs", type=int, default=60)
    parser.add_argument("--batches", type=int, default=10)
    args = parser.parse_args()
    if min(args.batches, args.runs) < 1:
        parser.error("positive run and batch counts required")
    assert hashlib.sha256(args.book.read_bytes()).hexdigest() == "b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61"
    rows = [[r[5] for r in group] for _, group in itertools.groupby(transcription(), key=lambda r: r[:2])]
    assert len(rows) == 38
    actual, gold = control_734()
    mask = iter(p == "?" for line in rows for p in line)
    damaged = [["?" if next(mask) else p for p in line] for line in actual]
    simulated, truth = synthetic(rows)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        write_model(args.book.read_text(encoding="utf8"), folder / "model")
        marginal_model(folder)
        subprocess.run(["c++", "-O3", "-std=c++17", HERE / "fit.cpp", "-o", folder / "fit"], check=True)
        trial(folder, "734", actual, 6, gold, args)
        trial(folder, "734 masked", damaged, 6, gold, args)
        trial(folder, "synthetic", simulated, 23, truth, args)
        trial(folder, "733", rows, 23, None, args)
        trial(folder, "733 shuffled", shuffled(rows), 23, None, args)


if __name__ == "__main__":
    main()
