"""Look up specified literal and alternative tracks for the early telegram."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decoder import ROOT, load, rows


def main():
    tables, _ = load()
    april = tables["april"]
    may = {row["coordinate"]: row["may14"] for row in rows(ROOT / "key/may14_spotchecks.tsv")}
    trials = {
        "first clusters": ("87", "77", "72", "63"),
        "same clusters, digits swapped": ("78", "77", "27", "36"),
        "urgency as two digits": ("89", "98"),
        "Tianjin as four adjacent groups": ("47", "37", "55", "37"),
        "Tianjin, digits swapped": ("74", "73", "55", "73"),
    }
    for label, groups in trials.items():
        print(label, " ".join(groups), " ".join(april[group] for group in groups), sep="\t")
    for group in ("ロ2", "ハ9", "イ8"):
        print("May manuscript", group, may[group], sep="\t")
    print("May manuscript\tト6\tDifferent written formula; no key credit for the direct gloss 希望致候")


if __name__ == "__main__":
    main()
