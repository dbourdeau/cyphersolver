#!/usr/bin/env python3
"""Second-pass comparison, leaving the preceding frozen replay intact."""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decoder import ROOT, coordinate, load, rows
from score import grade

EXPLICIT_EQUIVALENTS = {
    ("竜驤", "竜驤艦"),
    ("孟春", "孟春艦"),
    ("其他變事ナシ", "其他變ル事無シ"),
}


def amended(table, changes):
    amended_table = dict(table)
    for change in changes:
        group = change["coordinate"]
        if amended_table.get(group, "") != change["before"]:
            raise ValueError(f"Wrong base for revision: {change}")
        if change["status"].startswith("Exclude"):
            amended_table.pop(group)
        else:
            amended_table[group] = change["after"]
    return amended_table


def main():
    original, letters = load()
    changes = rows(ROOT / "key/refinements.tsv")
    september = amended(original["september"], [row for row in changes if row["layer"] == "august"])
    october = amended(september, [row for row in changes if row["layer"] == "october"])
    late_letters = dict(letters, R="ネ", S="ム", T="ヤ", V="キ")
    late_letters["L"] = "ワ"
    for latin, kana in late_letters.items():
        if len(latin + kana) != 2:
            raise ValueError(f"Invalid header: {latin} = {kana}")

    counts = {}
    with (ROOT / "REFINED.tsv").open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(["layer", "wire", "position", "group", "gloss", "prediction", "assessment"])
        for label, table, headers in (
            ("September recollation", september, letters),
            ("October selective comparison", october, late_letters),
        ):
            treatments = Counter()
            for entry in rows(ROOT / "witnesses/november.tsv"):
                if entry["kind"] != "code":
                    continue
                wire, pos, gloss = entry["wire"], entry["position"], entry["gloss"]
                if (wire, pos) == ("39", "6"):
                    group = "?1"
                    prediction = ""
                    assessment = "uncertain sign"
                else:
                    group = coordinate(entry["written"], headers)
                    prediction = table.get(group, "")
                    assessment = grade(prediction, gloss)
                    if (prediction, gloss) in EXPLICIT_EQUIVALENTS:
                        assessment = "equivalent"
                treatments[assessment] += 1
                writer.writerow([label, wire, pos, group, gloss, prediction, assessment])
            counts[label] = treatments
    for label, c in counts.items():
        print(f"{label}: {c['exact']}/{sum(c.values())} exact; "
              f"{c['exact'] + c['equivalent']}/{sum(c.values())} with documented equivalences; "
              f"{c['unmapped']} unmapped; {c['uncertain sign']} uncertain sign")
    print("October キ1 → 高雄丸 supports the damaged ?1 indirectly. It is excluded from matches.")


if __name__ == "__main__":
    main()
