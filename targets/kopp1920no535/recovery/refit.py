"""Rebuild the language score and repeat the four recorded searches offline."""

import argparse
from array import array
import csv
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
SEARCHES = {"e": "fit", "i": "variable", "three": "triple", "threefull": "triple"}


def objective(projection, table):
    state = 27**3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + (26 if glyph == "?" else ord(glyph) - ord("A"))
        total += table[index]
        state = index % 27**3
    return total / len(projection)


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding="ascii").splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def records(path):
    with path.open(encoding="ascii", newline="") as handle:
        return list(csv.reader(handle, delimiter="\t"))


def fit(stem, executable, work, workers, table):
    result = work / f"{stem}.tsv"
    with (HERE / f"{stem}.jobs").open("rb") as jobs, result.open("wb") as output:
        subprocess.run([str(work / executable), str(workers), str(work / "marginal.bin")],
                       cwd=work, stdin=jobs, stdout=output, check=True)
    fresh = sorted(records(result))
    saved = sorted(records(HERE / result.name))
    assert fresh == saved, (stem, "regenerated rows differ")
    scores = []
    for name, trial, width, archived, key, projection, *extra in saved:
        assert len(key.split(",")) == int(width)
        score = objective(projection, table)
        assert abs(score - float(archived)) <= 0.0000051
        scores.append((score, name, int(width), trial, extra))
    best = max(row for row in scores if row[3] == "0")
    control = max(row for row in scores if row[3] != "0")
    print(f"{stem}: {len(fresh)} identical rows, best fit {best[0]:.9f}"
          f" ({best[1]}, width {best[2]}), best shuffled fit {control[0]:.9f}", flush=True)


def offset_checks(work, table, padded):
    winner, = [r for r in records(HERE / "threefull.tsv") if r[1] == "0"]
    key = tuple(map(int, winner[4].split(",")))
    gaps = tuple(sorted(map(int, winner[6].split(","))))
    assert gaps == (115, 115, 310)
    index = sorted(range(960), key=lambda i: (key[i % len(key)], i))
    for moved in (0, 2):
        scores = []
        for cut in range(len(padded) + 1):
            intervals = list(gaps)
            intervals[moved] = cut
            cipher = padded
            for offset in sorted(intervals, reverse=True):
                cipher = cipher[:offset] + "?????" + cipher[offset:]
            projection = ["?"] * len(cipher)
            for column_cell, char in zip(index, cipher):
                projection[column_cell] = char
            projection = "".join(projection)
            scores.append((objective(projection, table), cut, projection))
        scores.sort(reverse=True)
        output = "".join(f"{cut}\t{value:.8f}\n" for value, cut, _ in scores)
        name = f"band{moved}.tsv"
        (work / name).write_bytes(output.encode("ascii"))
        assert (work / name).read_bytes() == (HERE / name).read_bytes()
        top_five = [row[2] for row in scores[:5]]
        common = sum(len(set(column)) == 1 for column in zip(*top_five))
        print(f"{name}: {len(scores)} identical offsets, peak {scores[0][1]}"
              f" at {scores[0][0]:.9f}, {common}/960 slots identical across top five", flush=True)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("repo", type=Path, help="local DB tree holding the frozen model sources")
    cli.add_argument("work", type=Path, help="new output directory for compiled and generated files")
    cli.add_argument("--workers", type=int, default=5)
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    streams = work / "streams"
    streams.mkdir()
    raw = (TARGET / "ciphertext.txt").read_text(encoding="ascii").strip()
    assert len(raw) == 944 and raw[500:504] == "SVSP"
    variants = {"6892ink": raw, "6892base": raw}
    for n in (0, 2, 4):
        offset = 500 + n
        variants[f"6892pad{n}"] = raw[:offset] + "?" + raw[offset:]
    for name, value in variants.items():
        (streams / (name + ".txt")).write_bytes((value + "\n").encode("ascii"))
    check_hashes(HERE / "source-hashes.txt", repo)
    subprocess.run([sys.executable, "-B", str(HERE / "model.py"),
                    str(repo), str(work / "marginal.bin")], check=True)
    check_hashes(HERE / "model-hash.txt", work)
    if (HERE / "derive_triple.py").exists():
        shutil.copyfile(HERE / "variable.cpp", work / "variable.cpp")
        subprocess.run([sys.executable, "-IB", str(HERE / "derive_triple.py")], cwd=work, check=True)
        assert (work / "triple.cpp").read_bytes() == (HERE / "triple.cpp").read_bytes()
    for name in dict.fromkeys(SEARCHES.values()):
        subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native",
                        str(HERE / f"{name}.cpp"), "-o", str(work / name)], check=True)
    table = array("f")
    table.frombytes((work / "marginal.bin").read_bytes())
    if sys.byteorder != "little":
        table.byteswap()
    assert len(table) == 27**4
    for stem, executable in SEARCHES.items():
        fit(stem, executable, work, args.workers, table)
    offset_checks(work, table, variants["6892pad4"])


if __name__ == "__main__":
    main()
