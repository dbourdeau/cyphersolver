"""Regenerate the language model and all three recorded ELLA searches."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
SEARCHES = (
    ("next6701", "fit", 48),
    ("ella", "variable", 40),
    ("elladeep", "variable", 40),
)


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding="ascii").splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="DB tree containing the hashed corpus files")
    parser.add_argument("work", type=Path, help="new directory for compiled files and refits")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    (work / "streams").mkdir()
    (work / "streams/6701ink.txt").write_bytes((TARGET / "ciphertext.txt").read_bytes())

    check_hashes(HERE / "source-hashes.txt", repo)
    model = work / "marginal.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo), str(model)], check=True)
    check_hashes(HERE / "model-hash.txt", work)
    print("Verified 19 corpus inputs and the regenerated 27^4 model.", flush=True)
    for program in ("fit", "variable"):
        subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native", str(HERE / f"{program}.cpp"),
                        "-o", str(work / program)], check=True)

    for name, program, count in SEARCHES:
        result = work / f"{name}.tsv"
        with (HERE / f"{name}.jobs").open("rb") as jobs, result.open("wb") as output:
            subprocess.run([str(work / program), str(args.workers), str(model)], cwd=work,
                           stdin=jobs, stdout=output, check=True)
        fresh = sorted(result.read_text(encoding="ascii").splitlines())
        saved = sorted((HERE / f"{name}.tsv").read_text(encoding="ascii").splitlines())
        assert len(fresh) == len(saved) == count, name
        assert fresh == saved, (name, "first differing row", next(zip(fresh, saved)))
        print(f"{name}: {count} identical seeded trial rows.", flush=True)


if __name__ == "__main__":
    main()
