"""List every sign position without a value in the local March lookup."""
import csv
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
replay = runpy.run_path(str(ROOT / "replay_samples.py"))
load_key = replay["load_key"]
tsv = replay["tsv"]


def main():
    key = load_key(Path(sys.argv[1]))
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("round", "sample", "doc145", "position", "graphic_label"))
    for label in ("initial", "hook"):
        for name, location, _, raw_glyphs, _ in tsv(ROOT / f"samples_{label}.tsv")[1:]:
            for position, glyph in enumerate(raw_glyphs.split(), 1):
                if glyph not in key:
                    writer.writerow((label, name, location, position, glyph))


if __name__ == "__main__":
    main()
