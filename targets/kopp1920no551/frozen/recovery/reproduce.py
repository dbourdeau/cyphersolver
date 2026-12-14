"""Rebuild the published model, check the 372 cut scores, and optionally refit the 20 streams."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import struct
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parents[1]
sys.path.insert(0, str(TARGET))
from replay import decipher

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate_sources(root):
    for line in (HERE / "sources.sha256").read_text().splitlines():
        expected, file = line.split(maxsplit=1)
        if sha(root / file) != expected:
            raise ValueError(f"Training input differs: {file}")

def compare_cuts(model, work):
    anchor = (TARGET / "frozen" / "anchored.txt").read_text().strip()
    with (TARGET / "frozen" / "screen.tsv").open(newline="") as stream:
        found, = [row for row in csv.reader(stream, delimiter="\t")
                  if row[:3] == ["6897gap300", "0", "22"]]
    order = [int(block) for block in found[4].split(",")]
    table = struct.unpack(f"={27**4}f", model.read_bytes())

    def score(text):
        prefix = 27**3 - 1
        total = 0.0
        for glyph in text:
            index = prefix * 27 + (26 if glyph == "?" else ord(glyph) - 65)
            total += table[index]
            prefix = index % (27**3)
        return total

    scores = [score(decipher(anchor[:cut] + "?????" + anchor[cut:], order))
              for cut in range(len(anchor) + 1)]
    maximum = max(scores)
    tied = [cut for cut, value in enumerate(scores) if value == maximum]
    assert len(scores) == 372 and tied == [305]
    assert abs(scores[300] - 436.49096941854805) < 1e-8
    assert abs(maximum - 456.56861359719187) < 1e-8
    (work / "gap-scores.tsv").write_text(
        "zero_based_cut\traw_model_score\n" +
        "".join(f"{cut}\t{value:.12f}\n" for cut, value in enumerate(scores)),
        encoding="utf-8"
    )
    print(f"{len(scores)} cuts with cut-300 order: 305 uniquely best at {maximum:.6f}; "
          f"cut 300 scored {scores[300]:.6f}.")

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("checkout", type=Path, help="Read-only checkout of Cyphersolver")
    cli.add_argument("work", type=Path, help="Output folder for generated model, fits and results")
    cli.add_argument("--fit", action="store_true", help="Also rerun the matched search and 19 shuffled refits")
    args = cli.parse_args()
    checkout, work = args.checkout.resolve(), args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    validate_sources(checkout)
    model = work / "marginal.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(checkout), str(model)], check=True)
    assert sha(model) == (HERE / "model.sha256").read_text().split()[0]
    print("Model and all 19 training source hashes agree.", flush=True)
    compare_cuts(model, work)
    if args.fit:
        exe = work / "fit"
        subprocess.run([os.environ.get("CXX", "clang++"), "-std=c++17", "-O3", "-march=native",
                        str(HERE / "fit.cpp"), "-o", str(exe)], check=True)
        result = work / "final-fits.tsv"
        with (HERE / "jobs.txt").open() as jobs, result.open("w") as output:
            subprocess.run([str(exe), "4", str(model)], cwd=HERE, stdin=jobs, stdout=output, check=True)
        subprocess.run([sys.executable, "-IB", str(HERE / "check_fit.py"), str(HERE), str(result)], check=True)

if __name__ == "__main__":
    main()
