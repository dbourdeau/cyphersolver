"""Rebuild the language model, framing variants, and 54 archived SALAMBO trials."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent


def check_hashes(base, manifest):
    for line in manifest.read_text(encoding="ascii").splitlines():
        want, name = line.split(maxsplit=1)
        assert sha256((base / name).read_bytes()).hexdigest() == want, name


def framing(groups, position):
    framed = []
    for group in groups:
        if len(group) == 6:
            framed.append(group[:position] + group[position + 1:])
        else:
            pivot = min(position, len(group))
            framed.append(group[:pivot] + "?" * (5 - len(group)) + group[pivot:])
    return "".join(framed)


def prepare(work):
    path = TARGET / "evidence/frozen/ink/6887-ledger.tsv"
    with path.open(encoding="ascii", newline="") as stream:
        groups = [row["group"] for row in csv.DictReader(stream, delimiter="\t")]
    literal = "".join(groups)
    assert literal == (TARGET / "ciphertext.txt").read_text(encoding="ascii").strip()
    assert len(literal) == 837 and literal.count("?") == 9
    streams = work / "streams"
    streams.mkdir()
    (streams / "6887final.txt").write_bytes((TARGET / "ciphertext.txt").read_bytes())
    for i in range(6):
        (streams / f"6887try{i}.txt").write_bytes((framing(groups, i) + "\n").encode("ascii"))
    assert (streams / "6887try4.txt").read_bytes() == (TARGET / "evidence/normalized-840.txt").read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="offline DB tree with the specified model references")
    parser.add_argument("work", type=Path, help="new local run directory")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir()
    assert args.workers > 0
    prepare(work)
    repo = args.repo.resolve()
    check_hashes(repo, HERE / "source-hashes.txt")
    model = work / "marginal.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo), str(model)], check=True)
    check_hashes(work, HERE / "model-hash.txt")
    print("Verified 19 corpus inputs and the regenerated 27^4 model.", flush=True)
    program = work / "variable"
    subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native", str(HERE / "variable.cpp"),
                    "-o", str(program)], check=True)
    for name, expected in (("v3-6887", 14), ("6887v", 40)):
        result = work / f"{name}.tsv"
        with (HERE / f"{name}.jobs").open("rb") as jobs, result.open("wb") as output:
            subprocess.run([str(program), str(args.workers), str(model)], cwd=work,
                           stdin=jobs, stdout=output, check=True)
        reproduced = sorted(result.read_bytes().splitlines())
        archived = sorted((HERE / f"{name}.tsv").read_bytes().splitlines())
        assert len(reproduced) == expected and reproduced == archived, name
        print(f"{name}: {expected} identical seeded trial rows.", flush=True)


if __name__ == "__main__":
    main()
