"""Apply the published numeric values and, optionally, the Dueñas print collation."""
import argparse
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published-only", action="store_true",
                        help="use only Bertomeu's explicit numeric values")
    args = parser.parse_args()
    with (ROOT / "key_1470_trial.tsv").open(encoding="utf-8") as stream:
        key = {row["sign"]: row["value"] for row in csv.DictReader(stream, delimiter="\t")
               if not args.published_only or row["basis"].startswith("Bertomeu")}
    source = (ROOT / "transcription/d56_transcription.md").read_text(encoding="utf-8")
    block = source.split("```", 2)[1]
    for line in block.splitlines():
        match = re.fullmatch(r"(C\d\d) (.+)", line)
        if match:
            symbols = match[2].split()
            decoded = [s if s in ('"mia"', "/", "[blot]") else key.get(s, f"[{s}]") for s in symbols]
            print(match[1], " ".join(decoded))


if __name__ == "__main__":
    main()
