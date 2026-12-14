"""Decode the Dresden radio telegram of 10 April 1913 (NARA T1022 roll 1126 frame 41).

Steps: split each ten-letter word into a five-letter stem and end, look both up in the
old Stamm/End table (values below, each attested in a decrypted message on ww1ciphers.com,
see stems_ends.tsv), then undo the Default slider (Schieber I) on figures 2-4 with key 720,
and look the group up in the Verkehrsbuch (VB, third edition).

Run:  python decode.py   (prints the decode and checks it against reading.tsv)
The key search over all 1000 settings is key_search.py.
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent
STRIPS = ("4709263581", "6273508194", "9083465271")  # Schieber I, figures 2, 3, 4
KEY = "720"

WORDS = ("oreptacuse bycygeglip cnipsedeld aftatadeas "
         "lixivasque aftatistry esferocliz perimageux").split()


def table():
    stems, ends = {}, {}
    with open(HERE / "stems_ends.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            target = stems if row["kind"] == "stem" else ends
            target[row["word"]] = [int(v) for v in row["value"].split("/")]
    return stems, ends


def deslide(group, key=KEY):
    out = list(group)
    for i, (strip, k) in enumerate(zip(STRIPS, key), start=1):
        out[i] = str((strip.index(group[i]) - strip.index(k)) % 10)
    return "".join(out)


def figures(word, stems, ends):
    return [f"{s:03d}{e:02d}" for s in stems[word[:5]] for e in ends[word[5:]]]


def main():
    stems, ends = table()
    rows = list(csv.DictReader(open(HERE / "reading.tsv", encoding="utf-8", newline=""), delimiter="\t"))
    for n, (word, row) in enumerate(zip(WORDS, rows), start=1):
        figs = figures(word, stems, ends)
        groups = [deslide(f) for f in figs]
        assert row["vb_group"] in groups, (word, groups, row["vb_group"])
        print(n, word, "/".join(figs), "->", "/".join(groups), "|", row["vb_entry"], f"({row['status']})")


if __name__ == "__main__":
    main()
