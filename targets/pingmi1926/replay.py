"""Recounts the figures of NOTES.md from the files of this folder. Exit code 1 if one differs.

    python replay.py
"""
import csv, importlib.util, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


rule = load("rule", HERE / "rule.py")
one = load("measure_phase1", HERE / "verification" / "measure_phase1.py")
two = one.p2
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print(("ok  " if got == want else "DIFF"), what, got if got == want else f"{got}, expected {want}")


check("example 軍 6511", rule.encode(6511), "8382")
check("the rule is one to one from 1 to 8100", sum(rule.decode(rule.encode(n)) == f"{n:04d}" for n in range(1, 8101)), 8100)

key = two.rows(HERE / "key.tsv")
table = {r["group"]: r["character"] for r in key}
follows = {r["group"] for r in key if r["public_number"] != "-" and rule.encode(r["public_number"]) == r["group"]}
check("groups in key.tsv", len(table), 590)
check("groups that follow the rule", len(follows), 514)
check("highest public number attested", max(r["public_number"] for r in key if r["public_number"] != "-"), "7893")

m = one.measure()
check("phase 1, M1 (failed)", m["M1"][:2] + (round(m["M1"][2], 3),), (73, 89, 0.045))
check("phase 1, M2 (failed)", m["M2"][:2] + (round(m["M2"][2], 3),), (30, 95, 0.126))
r = two.measure()
check("phase 2, M3, rule", r["M3"][:2], (222, 229))
check("phase 2, M3, by telegram", r["per telegram"], {"0568-019": (147, 153), "0615-002": (75, 76)})
check("phase 2, M3, misses", len(r["misses"]), 7)
check("phase 2, M4, table of the nine", r["M4"][:2], (166, 167))
check("characters absent from the table of the nine", r["unseen"][:2] + r["unseen distinct"], (48, 52, 41, 45))

char = {}
for name in ("tw.csv", "cn.csv"):
    with open(two.PUBLIC / name, encoding="utf-8", newline="") as f:
        for x in csv.DictReader(f):
            char.setdefault(x["code"], x["character"])
body = [x for x in two.rows(HERE / "0566-005_groups.tsv") for _ in range(int(x["occurrences"]))]
given = lambda x: "?" not in x["group"] and (x["group"] in table or char.get(rule.decode(x["group"])))
check("0566-005, groups", len(body), 105)
check("0566-005, in the table", sum(x["group"] in table for x in body), 40)
check("0566-005, with a character", sum(bool(given(x)) for x in body), 93)
check("0566-005, sure", sum(x["group"] in follows and x["digits"] == "sure" for x in body), 29)
check("0566-005, against the rule", sorted(x["group"] + table[x["group"]] for x in body
                                            if x["group"] in table and x["group"] not in follows),
      ["2191圍", "6382軍", "8990佳"])

other = HERE.parent / "yanxishan" / "consensus-frozen" / "TABLE-CONSENSUS-pingmi.tsv"
if other.exists():
    p = [(x["groupe"], x["clair"]) for x in two.rows(other) if x["niveau"] == "1"]
    norm = {c: k[-1] for k in two.CLASSES for c in k}
    common = [(g, norm.get(c, c)) for g, c in p if norm.get(c, c) in table.values()]
    numbers = two.public_numbers()
    check("other 平密 (#4800): pairs, characters in common, compatible groups, pairs that follow the rule",
          (len(p), len(common), sum(table.get(g) == c for g, c in common),
           sum(g in {rule.encode(n) for n in numbers.get(c, ())} for g, c in p)), (20, 14, 0, 0))
else:
    print("skip other 平密 (#4800): targets/yanxishan is not checked out")

print("replay:", "FAILED" if failed else "all figures found again")
sys.exit(1 if failed else 0)
