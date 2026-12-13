"""Regenerate the corpus model and the archived search jobs for dispatch 467."""
import argparse
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RUNS = (
    ("fv", "variable", 40), ("deep", "fit", 40),
    ("b", "fit", 52), ("bv", "variable", 42),
    ("c", "fit", 66), ("d", "variable", 70),
)
PREFERRED = 2  # fv and the older 467 comparison in deep


def check_hashes(base, manifest):
    for line in manifest.read_text(encoding="ascii").splitlines():
        want, name = line.split(maxsplit=1)
        assert sha256((base / name).read_bytes()).hexdigest() == want, name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="local DB tree with the hashed model inputs")
    parser.add_argument("work", type=Path, help="new run directory")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--preferred-only", action="store_true")
    args = parser.parse_args()
    assert args.workers > 0
    repo, work = args.repo.resolve(), args.work.resolve()
    work.mkdir()
    shutil.copytree(HERE / "streams", work / "streams")
    check_hashes(repo, HERE / "source-hashes.txt")
    model = work / "marginal.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo), str(model)], check=True)
    check_hashes(work, HERE / "model-hash.txt")
    print("Rebuilt the frozen language model from 19 repository inputs.", flush=True)
    for program in ("fit", "variable"):
        subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native",
                        str(HERE / f"{program}.cpp"), "-o", str(work / program)], check=True)

    for name, program, expected in (RUNS[:PREFERRED] if args.preferred_only else RUNS):
        path = work / f"{name}.tsv"
        with (HERE / f"{name}.jobs").open("rb") as jobs, path.open("wb") as output:
            subprocess.run([str(work / program), str(args.workers), str(model)], cwd=work,
                           stdin=jobs, stdout=output, check=True)
        fresh = sorted(path.read_bytes().splitlines())
        old = sorted((HERE / f"{name}.tsv").read_bytes().splitlines())
        assert len(fresh) == expected
        assert fresh == old, (name, next((i for i, (a, b) in enumerate(zip(fresh, old)) if a != b), None))
        print(f"{name}: reproduced {expected} archived trial rows.", flush=True)


if __name__ == "__main__":
    main()
