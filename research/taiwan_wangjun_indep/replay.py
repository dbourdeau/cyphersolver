"""Recounts the figures of README.md from pairs.tsv, pairs_second_copy.tsv and results.tsv. Exit code 1 if one differs.

    python replay.py

The rule of 東密 is the one written before these sheets were opened. Other rules are exploratory here.
The shuffles use their own seed, so the best one can differ a little from results.tsv.
"""
import csv, random, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def make(page, tens, units, last=79, swap=False):
    def f(n):
        p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
        if n < 1 or p >= last:
            return None
        return f"{page(p):02d}" + (units[u] + tens[t] if swap else tens[t] + units[u])
    return f


def page_dong(p):
    start = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10]
    return start + p % 10 if p // 10 % 2 == 0 else start - p % 10


def page_wei(p):
    q = p + 1 + (p > 28)
    return int("23987654"[q // 10] + str(q % 10))


RULES = {
    "東密": make(page_dong, "0975324681", "6853914027"),                                       # frozen, measured here
    "帷密": make(page_wei, "1067892354", "4532987601", 78),                                        # already published
    "勝師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),        # candidate of 00002-003
    "俊密": make(lambda p: (9 - p // 10) * 10 + (p + 1) % 10, "0864297531", "0246813579", 80),  # written on these sheets
}


def agrees(r, rule):
    return any(v and all(a in ("?", b) for a, b in zip(r["group"], v)) for v in map(rule, r["n"]))


P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
total = lambda rs: sum(r["k"] for r in rs)
count = lambda rs, test: (total(r for r in rs if test(r)), total(rs))


def cases(item, digits, rule):
    return [r for r in P if r["item"] == item and r["part"] == "body" and r["d"] >= digits and any(map(rule, r["n"]))]


def best(rs, rule, rnd=random.Random(1)):
    groups, numbers, top = [r["group"] for r in rs for _ in range(r["k"])], [r["n"] for r in rs for _ in range(r["k"])], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        top = max(top, sum(agrees({"group": g, "n": n}, rule) for g, n in zip(groups, numbers)))
    return top / max(1, len(groups))


dong = RULES["東密"]
check("example 軍 6511", dong(6511), "8696")
name = {r["item"]: r["code_name"] for r in P}
want = {(r["item"], r["test"]): r for r in rows(HERE / "results.tsv")}
sums = defaultdict(lambda: [0, 0])
for item in sorted(name):
    whole = cases(item, 4, dong)
    got = {"rule": count(whole, lambda r: agrees(r, dong)),
           "table": count([r for r in P if r["item"] == item and r["part"] == "body" and r["frozen_table"]], lambda r: r["frozen_table"] == r["character"]),
           "rule_new_characters": (sum(agrees(r, dong) for r in P if r["item"] == item and r["new_character"] == "1"), sum(r["item"] == item and r["new_character"] == "1" for r in P)),
           "rule_three_digits_or_more": count(cases(item, 3, dong), lambda r: agrees(r, dong))}
    for test, (k, n) in got.items():
        w = want[item, test]
        check(f"{item} {test}", (k, n), (int(w["agree"]), int(w["cases"])))
        for key in ("16" if item != "002-020100-00010-102" else "", "named" if name[item] == "東密" else ""):
            if key:
                sums[key, test][0] += k
                sums[key, test][1] += n
    if total(whole) >= 12:
        b, (k, n) = best(whole, dong), got["rule"]
        check(f"{item} verdict of the rule (best shuffle here {b:.3f})", "passed" if k / n >= .85 and k / n >= b + .30 else "failed", want[item, "rule"]["result"])
check("rule, 16 items of 王俊", sums["16", "rule"], [410, 814])
check("table, 16 items of 王俊", sums["16", "table"], [272, 297])
check("rule, ten sheets named 東密", sums["named", "rule"], [425, 483])
check("table, ten sheets named 東密", sums["named", "table"], [281, 291])

print("exploratory: other rules, three digits or more")
for item, code, w in (("002-090300-00002-263", "帷密", (201, 233)), ("002-090300-00003-027", "帷密", (56, 63)), ("002-020100-00008-035", "勝師密", (22, 28)),
                      ("002-080200-00001-062", "俊密", (39, 45)), ("002-080200-00001-061", "俊密", (53, 62)), ("002-080200-00002-008", "俊密", (93, 117))):
    X = cases(item, 3, RULES[code])
    check(f"{item} {code} (best shuffle {best(X, RULES[code]):.3f})", count(X, lambda r: agrees(r, RULES[code])), w)
clear = [r for r in P if r["item"] == "002-080200-00013-037" and r["n"]]
check("00013-037, public code without key, two digits or more", count(clear, lambda r: agrees(r, lambda n: f"{n:04d}")), (48, 53))
new = {(r["group"], r["character"]): agrees(r, dong) for r in P if r["code_name"] == "東密" and r["part"] == "body" and r["d"] == 4 and any(map(dong, r["n"])) and not r["frozen_table"]}
check("groups absent from the frozen table: fit the rule, do not", (sum(new.values()), len(new) - sum(new.values())), (103, 47))

print("second copy of two sheets")
Q = rows(HERE / "pairs_second_copy.tsv")
for r in Q:
    r["n"], r["k"], r["d"] = [int(x) for x in r["public_numbers"].split()], int(r["places"]), 4 - r["group"].count("?")
for item in ("002-090101-00002-099", "002-090101-00002-104"):
    B = [r for r in Q if r["item"] == item and r["part"] == "body"]
    three = [r for r in B if r["d"] >= 3 and any(map(dong, r["n"]))]
    whole = [r for r in three if r["d"] == 4]
    fresh = [r for r in B if r["new_character"] == "1"]
    got = {"rule": count(whole, lambda r: agrees(r, dong)), "table": count([r for r in B if r["frozen_table"]], lambda r: r["frozen_table"] == r["character"]),
           "rule_new_characters": (sum(agrees(r, dong) for r in fresh), len(fresh)), "rule_three_digits_or_more": count(three, lambda r: agrees(r, dong))}
    for test, value in got.items():
        w = want[item, "second_copy_" + test]
        check(f"{item} second copy, {test}", value, (int(w["agree"]), int(w["cases"])))
    b, (k, n) = best(whole, dong), got["rule"]
    check(f"{item} second copy, verdict (best shuffle here {b:.3f})", "passed" if k / n >= .85 and k / n >= b + .30 else "failed", want[item, "second_copy_rule"]["result"])
X = rows(HERE / "second_copy_differences.tsv")
for item, w1, w2 in (("002-090101-00002-099", (91, 106), (95, 107)), ("002-090101-00002-104", (73, 90), (81, 101))):
    d = [r for r in X if r["item"] == item]
    gain = [sum(r["rule_agrees_second"] in v for r in d) - sum(r["rule_agrees_first"] in v for r in d) for v in (("yes",), ("yes", "no"))]
    check(f"{item} differing places account for the change of the count", gain, [w2[0] - w1[0], w2[1] - w1[1]])
sys.exit(bool(failed))
