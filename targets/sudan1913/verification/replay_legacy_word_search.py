"""Run the archived February 1914 beam with the repository's Cobham corpus."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_words = HERE.parents[1] / "cobham1588/wordfreq.tsv"
    parser.add_argument("--wordfreq", type=Path, default=default_words)
    parser.add_argument("--scratch", type=Path, help="Parent folder for the temporary replay tree")
    args = parser.parse_args()
    if not args.wordfreq.is_file():
        parser.error(f"Word-frequency table unavailable at {args.wordfreq}. Pass --wordfreq.")

    with tempfile.TemporaryDirectory(prefix="sudan-beam-", dir=args.scratch) as scratch:
        root = Path(scratch).resolve()
        archive = root / "verification"
        archive.mkdir()
        for name in ("word_search.py", "key_test.py"):
            shutil.copyfile(HERE / name, archive / name)
        corpus = root / "flemming1716_package_2026-12-06/wt-flemming1716/targets/cobham1588"
        corpus.mkdir(parents=True)
        shutil.copyfile(args.wordfreq, corpus / "wordfreq.tsv")
        subprocess.run([sys.executable, "-B", str(archive / "word_search.py"), "3000"],
                       cwd=archive, check=True)
        if (archive / "beam-3000.json").read_bytes() != (HERE / "beam-3000.json").read_bytes():
            raise SystemExit("The replayed beam differs from the archived result.")


if __name__ == "__main__":
    main()
