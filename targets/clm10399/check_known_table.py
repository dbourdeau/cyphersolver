"""Apply the known letter table (George Lasry, rusdorff1625), as it stands in ../haga1632/key.tsv, to the 15 runs.

Run in this folder: python3 -I -B check_known_table.py . ../haga1632/key.tsv
Two-digit rows only. A group with an unread digit has no value. Nothing is fitted here.
"""
import sys

folder, table = sys.argv[1:3]
key = {}
for line in open(table, encoding="utf-8").read().splitlines()[1:]:
    cell = line.split("\t")
    if cell[0].isdigit() and len(cell[0]) == 2 and len(cell[1]) == 1 and cell[1].isalpha():
        key[cell[0]] = cell[1]

right = total = whole = runs = 0
for line in open(folder + "/transcription-clm10399-v23.tsv", encoding="utf-8"):
    if line[0] == "#":
        continue
    run, _, groups, gloss, aligned = line.rstrip("\n").split("\t")
    out = "".join(key.get(g.rstrip("?"), "_") for g in groups.split())
    want = {"3": "schuabachii", "14": "nosto"}.get(run, aligned)
    assert len(out) == len(want), run
    hits = sum(a == b for a, b in zip(out, want))
    word = {"14": "nostro", "3": "schuabachii"}.get(run, aligned)
    ok = out == word
    right += hits
    total += len(want)
    whole += ok
    runs += 1
    print(run, gloss, out, f"{hits}/{len(want)}", "whole" if ok else "-", sep="\t")
print(f"groups {right} of {total}; words whole {whole} of {runs}")
