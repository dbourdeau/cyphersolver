"""Decode the four messages with ../key.tsv (Brice Dudout's table) and key_added.tsv. Value of n with Chiffrant c: cell (n - c + 6) % 90 + 10.
S1, S2: first undo the columnar transposition of 1915 (key words Burglengenfeld, Schongau). Run: python replay.py [--write] [--old]  (--old: ../key.tsv alone)"""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent
def table(p):
    lines = [l for l in p.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    return {int(r["code"]): r["value"] for r in csv.DictReader(lines, delimiter="\t")}
KEY = table(H.parent / "key.tsv")
if "--old" not in sys.argv: KEY.update(table(H / "key_added.tsv"))
MSG = {}
for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if l and not l.startswith("#"): MSG[l[:2]] = MSG.get(l[:2], "") + "".join(l[2:].split())
def untranspose(figs, word, rows):
    n = len(word); order = sorted(range(n), key=lambda i: (word[i], i)); col = {}
    for j, i in enumerate(order): col[i] = figs[j * rows:(j + 1) * rows]
    return "".join(col[i][r] for r in range(rows) for i in range(n))
def pairs(s): return [int(s[i:i + 2]) for i in range(0, len(s), 2)]
S1 = pairs(untranspose(MSG["S1"][2:], "burglengenfeld", 16))[:-5]      # the last five pairs, 00 00 01 23 45, are filling
S2 = pairs(untranspose(MSG["S2"][2:], "schongau", 2))
WA, WB = pairs(MSG["WA"]), pairs(MSG["WB"])
rows = []
for name, nums, c in (("S1", S1, S1[-5]), ("S2", S2, 99), ("WA", WA, WA[0]), ("WB", WB, WB[0])):
    rows.append(name + " " + " ".join(KEY.get((n - c + 6) % 90 + 10, "?") for n in nums))
print("\n".join(rows))
if "--write" in sys.argv: (H / "decryption.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")
