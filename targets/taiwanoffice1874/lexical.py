"""Count reviewed cipher words with their marked holes against the staged profile."""

from collections import Counter
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def main():
    totals = Counter()
    holes = Counter()
    gloss_only = Counter()
    with (ROOT / "witnesses/lexical-coverage.tsv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            status = row["status"]
            if status not in {"read", "hole", "period gloss"}:
                raise ValueError(f"Unknown lexical status: {status}")
            count = len(row["decoded_lexical_units"].split())
            totals[row["wire"]] += count
            if status == "hole":
                holes[row["wire"]] += count
            if status == "period gloss":
                gloss_only[row["wire"]] += count

    profile = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    included_total = included_read = 0
    print("wire\tread\tcipher_words\tholes\tshare\tkey_read")
    for entry in profile["outcome"]["texts"]:
        wire = entry["doc"]
        total, hole = totals[wire], holes[wire]
        read = total - hole
        included = entry["state"] in {"read", "read in part"}
        print(f"{wire}\t{read}\t{total}\t{hole}\t{read / total:.4f}\t{read - gloss_only[wire]}")
        reading = (ROOT / entry["reading"]).read_text(encoding="utf-8")
        marked = [word for span in re.findall(r"⟦(.*?)⟧", reading) for word in span.split()]
        marked_holes = sum("[" in word or "]" in word for word in marked)
        if (len(marked), marked_holes) != (total, hole):
            raise ValueError(f"Marked reading and word ledger disagree for {wire}")
        if (total, hole) != (entry["cipher_words"], entry["holes"]):
            raise ValueError(f"Profile and word ledger disagree for {wire}")
        if abs(entry["read_share"] - read / total) > 0.00005:
            raise ValueError(f"Profile read share disagrees for {wire}")
        if included:
            included_total += total
            included_read += read

    read_all = sum(totals.values()) - sum(holes.values())
    print(f"Key alone: {read_all - sum(gloss_only.values())}/{sum(totals.values())}")
    print(f"Headline, key and legible interlinear gloss: {included_read}/{included_total}")
    if abs(profile["outcome"]["fraction_read"] - included_read / included_total) > 0.00005:
        raise ValueError("Profile headline share disagrees with the word ledger")


if __name__ == "__main__":
    main()
