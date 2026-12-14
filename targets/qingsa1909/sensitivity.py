"""Replay the three 2199 donor readings through the frozen Hong comparison."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
HISTORY = HERE / "verification/history-frozen"
CORRECTION = HERE / "verification/correction"


def run(folder, name):
    return subprocess.check_output([sys.executable, "-IB", str(folder / name)], encoding="utf-8")


def main():
    prior = (HISTORY / "inputs/sa_2199_rows.txt").read_text(encoding="utf-8")
    corrected = (CORRECTION / "sa_2199_rows.txt").read_text(encoding="utf-8")
    third_digit_only = prior.replace("68444", "68244")
    if prior.count("68444") != 1 or third_digit_only.replace("74485", "54485") != corrected:
        raise ValueError("The corrected donor must contain exactly the recorded changes")
    cases = (("older", prior), ("third-digit-2", third_digit_only), ("third-digit-2-and-leading-5", corrected))
    with TemporaryDirectory(prefix=".sa-sensitivity-", dir=HERE) as temporary:
        folder = Path(temporary) / "history"
        shutil.copytree(HISTORY, folder)
        # Give the frozen script the same two exact patches without packaging the rest of the PR.
        shutil.copyfile(CORRECTION / "pr1873_paris_extract.json", folder / "inputs/pr1873_files.json")
        older_paris = run(folder, "paris.py")
        if older_paris.encode("utf-8") != (folder / "PARIS_RESULT.txt").read_bytes():
            raise ValueError("Old Paris result does not reproduce from the scoped evidence")
        for label, figures in cases:
            (folder / "inputs/sa_2199_rows.txt").write_bytes(figures.encode("utf-8"))
            result = run(folder, "replay.py")
            if label == "older" and result.encode("utf-8") != (folder / "REPLAY_RESULT.txt").read_bytes():
                raise ValueError("Old Hong result does not reproduce")
            print(label, "2199 row 2:", figures.splitlines()[1])
            for line in result.splitlines():
                if line.startswith(("7\t", "9\t", "2199:", "2049:", "Source collision")):
                    print(line)
        print(run(folder, "paris.py"), end="")


if __name__ == "__main__":
    main()
