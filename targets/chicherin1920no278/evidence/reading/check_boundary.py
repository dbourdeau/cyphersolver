"""Summarize grammar mismatches near the interference note and informative alternatives."""

from pathlib import Path
import csv
import runpy


HERE = Path(__file__).resolve().parent


def main():
    analysis = runpy.run_path(str(HERE / "check_columns.py"))
    rows = (HERE.parents[1] / "decryption.txt").read_text(encoding="utf-8").splitlines()
    columns = list(zip(*rows))
    anchors = analysis["load_expected"](40, 21)
    eighth = anchors[7]
    for name, limits in (("early", range(15)), ("late", range(15, 40))):
        shared = [(row + 1, columns[7][row], eighth[row]) for row in limits if row in eighth]
        print(f"C8 {name}: {sum(actual == expected for _, actual, expected in shared)}/{len(shared)} matches")
        print(" ", shared)

    with (HERE.parents[1] / "cells.tsv").open(encoding="utf-8", newline="") as source:
        window = [entry for entry in csv.DictReader(source, delimiter="	")
                  if entry["column"] == "8" and int(entry["row"]) <= 20]
    for offset in range(0, len(window), 5):
        group = window[offset:offset + 5]
        print(f"Rows {group[0]['row']}–{group[-1]['row']}: {group[0]['source']}, "
              f"ink {group[0]['ink_position']}–{group[-1]['ink_position']}, "
              f"{''.join(cell['letter'] for cell in group)}")

    ranked = sorted(analysis["changes"](columns, anchors), reverse=True)
    swaps = (item for item in ranked if item[1][0] == "swap"
             and columns[item[1][1]] != columns[item[1][2]])
    rolls = (item for item in ranked if item[1][0] == "roll" and len(set(columns[item[1][1]])) > 1)
    for results in (swaps, rolls):
        score, alteration = next(results)
        print(f"Best alteration with different visible material: "
              f"{analysis['describe'](alteration)}, score change {score}.")

    first = columns[7][:15]
    early_anchors = {row: value for row, value in eighth.items() if row < 15}
    best_roll = max((analysis["column_score"](first, early_anchors, roll), roll)
                    for roll in range(1, len(first)))
    score, roll = best_roll
    print(f"Exploratory roll of C8 rows 1–15 only: roll {roll}, "
          f"{(score + len(early_anchors)) // 2}/{len(early_anchors)} anchored matches.")


if __name__ == "__main__":
    main()
