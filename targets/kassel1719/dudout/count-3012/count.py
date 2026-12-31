#!/usr/bin/env python3
"""Recount of kassel1719 with the clear copies (rule: RULE.txt). Usage: python count.py [target folder]

Reads the two reading files and decisions.tsv; prints the counts for each letter and the control draw."""
import csv, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[1]


def words(text):
    out = [w.strip(".,;:!?\"'()") for w in re.sub(r"⟨[^⟩]*⟩", " ", text).split()]
    return [w for w in out if w]


l42 = (TARGET / "reading_L42.md").read_text(encoding="utf-8")
texts = {"L42": words("\n".join(l for l in l42.splitlines() if l.startswith("⟨")))}
parts = re.split(r"^## `(L\d+)`.*$", (TARGET / "reading_june1719_de.md").read_text(encoding="utf-8"), flags=re.M)
for i in range(1, len(parts), 2):
    texts[parts[i]] = words(parts[i + 1])

rows = list(csv.DictReader((HERE / "decisions.tsv").open(encoding="utf-8"), delimiter="\t"))
marked = {(k, i + 1): w for k, t in texts.items() for i, w in enumerate(t) if "[" in w or "]" in w}
assert {(r["letter"], int(r["place"])): r["word"] for r in rows} == marked, "decisions.tsv does not match the readings"

tot = [0, 0, 0, 0, 0]
print("letter  words  key alone     key or clear copy (of these, quoted)   also the printed book")
for k in ("L42", "L41", "L43", "L44", "L46", "German", "all"):
    if k in texts:
        r = [x for x in rows if x["letter"] == k]
        n = len(texts[k])
        key = n - len(r)
        clear = key + sum(x["decision"] == "read" for x in r)
        quoted = key + sum(x["decision"] == "read" and x["grade"] == "A" for x in r)
        book = key + sum(x["decision"] == "read" or x["book"] == "yes" for x in r)
        v = [n, key, clear, quoted, book]
        if k != "L42":
            tot = [a + b for a, b in zip(tot, v)]
        else:
            first = v
    else:
        v = tot if k == "German" else [a + b for a, b in zip(tot, first)]
    n = v[0]
    print(f"{k:7}{n:5}  {v[1]:4} {100*v[1]/n:5.1f}%   {v[2]:4} {100*v[2]/n:5.1f}%  ({v[3]:3} {100*v[3]/n:5.1f}%)          {v[4]:4} {100*v[4]/n:5.1f}%")

pool = [(k, i + 1, w) for k in ("L42", "L41", "L43", "L44", "L46") for i, w in enumerate(texts[k]) if "[" not in w]
print("control draw:", "; ".join(f"{k} {i} {w}" for k, i, w in random.Random(17190629).sample(pool, 20)))
