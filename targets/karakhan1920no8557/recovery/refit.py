"""Rebuild the 8557 model and reproduce every saved observed and shuffled fit."""

import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = {letter: number for number, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ?")}
RUNS = {"55": (range(12, 36), range(3)), "55controls": ([19], range(40)), "55all": (range(12, 36), range(40))}


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding="ascii").splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def objective(projection, table):
    state = 27**3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + ALPHABET[glyph]
        total += table[index]
        state = index % 27**3
    return total / len(projection)


def fit(stem, work, workers, table, wire):
    with (HERE / f"{stem}.jobs").open("rb") as jobs, (work / f"{stem}.tsv").open("wb") as output:
        subprocess.run([str(work / "fit"), str(workers), str(work / "marginal.bin")],
                       cwd=work, stdin=jobs, stdout=output, check=True)
    with (work / f"{stem}.tsv").open(newline="", encoding="ascii") as fresh, (
            HERE / f"{stem}.tsv").open(newline="", encoding="ascii") as archived:
        new = sorted(csv.reader(fresh, delimiter="\t"))
        old = sorted(csv.reader(archived, delimiter="\t"))
    assert new == old, (stem, "saved and regenerated trial rows differ")

    widths, trials = RUNS[stem]
    grid = {(width, trial) for width in widths for trial in trials}
    assert len(old) == len(grid) and {(int(r[2]), int(r[1])) for r in old} == grid
    controls, originals = [], []
    for name, trial, width, saved, ranking, projection in old:
        assert name == "6861"
        width = int(width)
        ranks = [int(rank) for rank in ranking.split(",")]
        assert sorted(ranks) == list(range(width))
        block_order = sorted(range(width), key=ranks.__getitem__)
        inverse = "".join(projection[column::width] for column in block_order)
        assert Counter(inverse) == Counter(wire)
        assert [i for i, ch in enumerate(inverse) if ch == "?"] == [i for i, ch in enumerate(wire) if ch == "?"]
        calculated = objective(projection, table)
        assert isclose(calculated, float(saved), rel_tol=5.1e-6, abs_tol=5.1e-8)
        if trial == "0":
            assert inverse == wire
            originals.append((calculated, width, ranks, projection))
        else:
            controls.append((calculated, width, int(trial)))
    score, width, ranks, projection = max(originals)
    key = json.loads((TARGET / "key.json").read_text(encoding="utf-8"))
    assert width == key["width"] == 19 and ranks == key["wire_block_for_each_plain_column_zero_based"]
    assert projection == (TARGET / "decryption.txt").read_text(encoding="ascii").strip()
    null, null_width, null_trial = max(controls)
    print(f"{stem}: {len(new)} identical rows; observed {score:.9f} at width {width}; "
          f"best of {len(controls)} shuffled fits {null:.9f} at width {null_width}, trial {null_trial}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repo", type=Path, help="local repository tree with the frozen training inputs")
    cli.add_argument("work", type=Path, help="new directory for generated files")
    cli.add_argument("--workers", type=int, default=5)
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0 and TARGET not in (work, *work.parents)
    wire = (TARGET / "ciphertext.txt").read_bytes()
    assert len(wire) == 283 and wire.count(b"?") == 10
    work.mkdir()
    (work / "streams").mkdir()
    (work / "streams/6861.txt").write_bytes(wire)
    check_hashes(HERE / "source-hashes.txt", repo)
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo),
                    str(work / "marginal.bin")], check=True)
    check_hashes(HERE / "model-hash.txt", work)
    subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native", str(HERE / "fit.cpp"),
                    "-o", str(work / "fit")], check=True)
    table = array("f")
    table.frombytes((work / "marginal.bin").read_bytes())
    assert len(table) == 27**4
    for stem in RUNS:
        fit(stem, work, args.workers, table, wire.decode("ascii"))


if __name__ == "__main__":
    main()
