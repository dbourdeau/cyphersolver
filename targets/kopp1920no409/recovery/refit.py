"""Rebuild the fixed corpus and rerun both archived 409 searches offline."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check import context_control, read_model, verify


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path, help="local DB tree holding the frozen corpus files")
    parser.add_argument("work", type=Path, help="new directory for the model, fitter and trial outputs")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    assert args.workers > 0
    repo, work = args.repo.resolve(), args.work.resolve()
    work.mkdir()
    for line in (HERE / "source-hashes.txt").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        assert sha256((repo / name).read_bytes()).hexdigest() == digest, name
    model = work / "marginal.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo), str(model)], check=True)
    weights = read_model(model)
    print("All 19 source hashes and the regenerated model matched.", flush=True)
    compiler = work / "fit"
    subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native", "-pthread",
                    str(HERE / "fit.cpp"), "-o", str(compiler)], check=True)
    streams = work / "streams"
    streams.mkdir()
    (streams / "6893ink.txt").write_bytes((HERE.parent / "ciphertext.txt").read_bytes())
    for stem in ("e", "f"):
        with (HERE / (stem + ".jobs")).open("rb") as jobs, (work / (stem + ".tsv")).open("wb") as out:
            subprocess.run([str(compiler), str(args.workers), str(model)], cwd=work,
                           stdin=jobs, stdout=out, check=True)
    verify(weights, work)
    context_control(weights)
    print("All 90 sorted trial rows are identical to the archive.")


if __name__ == "__main__":
    main()
