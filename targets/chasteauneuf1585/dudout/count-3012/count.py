"""Count the words of the six-line block, by the key alone and by the key or the slip.

Run: python count.py   (writes words.tsv, prints the counts and the control draw)
The key-alone status of each sign is taken from ../../compare_block.py, unchanged.
"""
import csv
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent.parent if (HERE.parent.parent / "compare_block.py").exists() else Path(sys.argv[1])

# Word divisions of the slip, one row per cipher line; a number is the count of signs.
# A word that runs over a line end is written once, with signs on both lines.
WORDS = """Chose:5 que:1 je:1 leur:4 ay:2 bien:1 asseuré:6 n'estre:6 poinct:1 et:1 que:1 jamais:6
il:2 n'y:2 entrera:7 encores:7 qu'il:1 en:2 soit:4 fort:4
recherché:8 si:2 la:2 Royne+d'Angleterre:1 &:1 les:3 protestans:10 ne:2 luy:3
en:2 donnent:6 occasion:7 par:1 le:2 secours:7 que:1 l'on:2 dict:1 qu'ilz:2 veullent:7
donner:5 à:1 ceux:5 de:2 la:2 religion:8 pour:1 les:3
maintenir:9 contre:6 les:3 edictz:5 du:1 Roy:1 [6.28]:1 [6.29]:1 [6.30]:1""".split()

out = subprocess.run([sys.executable, str(TARGET / "compare_block.py"), "--show"],
                     capture_output=True, text=True, check=True).stdout
signs = [r.split("\t") for r in out.splitlines() if r.count("\t") == 5]
assert len(signs) == 189
with (HERE / "decisions.tsv").open(encoding="utf-8") as f:
    decided = {r["word"]: r for r in csv.DictReader(f, delimiter="\t")}

rows, i = [], 0
for item in WORDS:
    names, n = item.rsplit(":", 1)
    part = signs[i:i + int(n)]
    i += int(n)
    values = " ".join(s[3] if s[5] == "count" else "?" for s in part)
    for name in names.split("+"):
        # l'on: its end is in the sign at 4.29, so the two literal signs do not complete it.
        by_key = all(s[5] == "count" for s in part) and name != "l'on"
        d = decided.get(name)
        assert by_key != bool(d), name
        rows.append([len(rows) + 1, name, f"{part[0][0]}-{part[-1][0]}" if len(part) > 1 else part[0][0],
                     values, "read" if by_key else "open",
                     "read" if by_key else ("read with the slip" if d["decision"] == "slip" else "open"),
                     "" if by_key else d["reason"]])
assert i == 189 and len(decided) == sum(r[4] == "open" for r in rows)
with (HERE / "words.tsv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["n", "word", "positions", "values_by_key", "key_alone", "key_or_slip", "reason"])
    w.writerows(rows)

total = len(rows)
key = sum(r[4] == "read" for r in rows)
both = sum(r[5] != "open" for r in rows)
print(f"words, each final sign one word: key alone {key}/{total} = {key/total:.4f}; key or slip {both}/{total} = {both/total:.4f}")
print(f"words, final run as one word:    key alone {key}/{total-2} = {key/(total-2):.4f}; key or slip {both}/{total-2} = {both/(total-2):.4f}")
print(f"words of the slip only:          key alone {key}/{total-3} = {key/(total-3):.4f}; key or slip {both}/{total-3} = {both/(total-3):.4f}")
k = sum(s[5] == "count" for s in signs)
filled = {"1.7", "1.14", "1.27", "1.28", "1.32", "2.7", "3.13", "4.29", "4.31", "5.29", "6.3", "6.26", "6.27"}
assert all(s[5] == "open" for s in signs if s[0] in filled)
print(f"signs: key alone {k}/189 = {k/189:.4f}; key or slip {k+len(filled)}/189 = {(k+len(filled))/189:.4f}")
draw = sorted(random.Random(15851016).sample([r for r in rows if r[4] == "read"], 20))
print("control:", "; ".join(f"{r[0]} {r[1]} [{r[3]}]" for r in draw))
