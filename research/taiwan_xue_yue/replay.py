"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

A character counts once per item, at its earliest place with three visible digits (column first_place). It agrees when every
visible digit is the one foretold. The shuffles have their own seeds, so the best one can differ a little from README.md.
The eighteen other rules are recounted only if research/taiwan_00007_serie1/rules.py (a separate contribution) is present.
"""
import csv, random, runpy, sys
from collections import Counter, defaultdict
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


def dong(n):
    """The rule of the code 東密, as written for the telegrams of 王俊."""
    m = n - 1
    if not 0 <= m < 8000:
        return None
    p = m // 100
    page = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10))
    return f"{page:02d}{'0975324681'[m // 10 % 10]}{'6853914027'[m % 10]}"


def item_00002_003(n):
    m = n - 1
    p = m // 100
    return f"{99 - p if p < 20 else p - 19:02d}{'0759368142'[m // 10 % 10]}{'1357924680'[m % 10]}" if p < 119 else None


def zhong(n):
    m = n - 1
    p, t, u = m // 100, m // 10 % 10, m % 10
    a, b = divmod(p + 26, 10)
    return f"{a}{b}{(u + b) % 10}{(t + a) % 10 if p % 2 else (a - 1 - t) % 10}" if p < 74 else None


public = lambda n: f"{n:04d}"
P = rows(HERE / "pairs.tsv")
NUM = {}
for r in P:
    r["d"] = 4 - r["group"].count("?")
    NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
sel = lambda item, digits=3, **k: [r for r in P if r["item"] == item and r["d"] >= digits and all(r[a] == b for a, b in k.items())]
fits = lambda g, w: all(a in ("?", b) for a, b in zip(g, w))


def score(rule, places, num=NUM):
    k = n = 0
    for r in places:
        out = [g for g in map(rule, num[r["character"]]) if g]
        n += bool(out)
        k += any(fits(r["group"], g) for g in out)
    return k, n


def best(f, chars):
    rnd, cs, top = random.Random(1), sorted(chars), 0
    for _ in range(200):
        q = cs[:]
        rnd.shuffle(q)
        k, n = f({a: NUM[b] for a, b in zip(cs, q)})
        top = max(top, k / max(n, 12))
    return round(top, 3)


def test(what, rule, places, want):
    check(what, score(rule, places), want)
    if want[0]:
        print("     best of 200 shuffles", best(lambda z: score(rule, places, z), {r["character"] for r in places}))


A, B, C = (sel(i, first_place="yes") for i in ("003", "051", "089"))
test("-003, rule of 東密", dong, A, (41, 43))
test("-051, rule of 東密", dong, B, (72, 80))
test("-089, rule of 東密", dong, C, (0, 68))
test("-089, public code", public, C, (62, 68))
text = [r for r in C if r["part"] == "body"]
check("-089, public code, characters first met in the address, in the text", (score(public, [r for r in C if r["part"] != "body"]), score(public, text)), ((25, 26), (37, 42)))
for item, places in (("-003", A), ("-051", B)):
    check(f"{item}, public code, 00002-003, 中密", [score(f, places)[0] for f in (public, item_00002_003, zhong)], [0, 0, 0])
check("-089, 00002-003, 中密", [score(f, C)[0] for f in (item_00002_003, zhong)], [0, 0])

body = lambda item, digits: sel(item, digits, measured="yes")
seen_a = {r["character"] for r in P if r["item"] == "003" and r["measured"] == "yes"}
new = [r for r in B if r["character"] not in seen_a]
test("-051, characters not on -003, rule of 東密", dong, new, (55, 62))
seen_ab = seen_a | {r["character"] for r in P if r["item"] == "051" and r["measured"] == "yes"}
test("-089, characters not on the two others, public code", public, [r for r in C if r["character"] not in seen_ab], (34, 38))
for item, want in (("003", (55, 57)), ("051", (103, 112))):
    check(f"-{item}, rule of 東密, every place", score(dong, body(item, 3)), want)
check("-089, public code, every place", score(public, body("089", 3)), (83, 89))


def learn(places, num=NUM):
    """Page, tens and units tables of n - 1, by majority."""
    v = defaultdict(Counter)
    for r in places:
        m, g = num[r["character"]][0] - 1, r["group"]
        if "?" not in g[:2]:
            v["p", m // 100][g[:2]] += 1
        for k, x in ((("t", m // 10 % 10), g[2]), (("u", m % 10), g[3])):
            if x != "?":
                v[k][x] += 1
    key = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def rule(n):
        m = n - 1
        k = ("p", m // 100), ("t", m // 10 % 10), ("u", m % 10)
        return "".join(key[x] for x in k) if all(x in key for x in k) else None
    return rule


def carried(train, places, what, want):
    f = lambda z=NUM: score(learn(train, z), places, z)
    check(what, f(), want)
    print("     best of 200 shuffles", best(f, {r["character"] for r in train + places}))


carried(body("003", 3), new, "tables learned on -003 alone, new characters of -051", (19, 21))
carried(body("003", 3) + body("051", 3), [r for r in C if r["character"] not in seen_ab], "tables learned on -003 and -051, new characters of -089", (0, 30))


def same_number(train, places):
    form = {}
    for r in train:
        if r["character"] not in form or r["d"] > 4 - form[r["character"]].count("?"):
            form[r["character"]] = r["group"]

    def alike(g, h):
        k = [(x, y) for x, y in zip(g, h) if "?" not in (x, y)]
        return len(k) >= 2 and all(x == y for x, y in k)
    common = [r for r in places if r["character"] in form]
    return sum(alike(r["group"], form[r["character"]]) for r in common), len(common)


check("same character, same number, -003 to -051", same_number(body("003", 3), B), (10, 11))
check("same character, same number, -003 and -051 to -089", same_number(body("003", 3) + body("051", 3), C), (0, 22))

outside = lambda item: score(public, [r for r in sel(item, 3) if r["measured"] == "no"])
check("address and signature in the public code", (outside("003"), outside("051"), outside("089")), ((12, 13), (29, 32), (6, 6)))

K = rows(HERE / "key.tsv")
check("key.tsv: rows, numbers", (len(K), len({r["group"] for r in K})), (43, 43))
check("key.tsv: agreement with the rule", all((r["rule_agrees"] == "yes") == any(dong(int(n)) == r["group"] for n in r["public_numbers"].split()) for r in K), True)
check("key.tsv: rule, table of 王俊", dict(Counter((r["rule_agrees"], r["in_wang_jun_table"]) for r in K)), {("yes", "same"): 16, ("yes", "absent"): 20, ("no", "same"): 1, ("no", "absent"): 5, ("no", "other"): 1})

folder = HERE.parent / "taiwan_00007_serie1"
if (folder / "rules.py").exists():
    others = {k: f for k, f in runpy.run_path(str(folder / "rules.py"))["RULES"].items() if k not in ("007", "public code")}
    check("most characters explained by any of the eighteen other rules", [max(score(f, places)[0] for f in others.values()) for places in (A, B, C)], [1, 0, 0])
else:
    print("--   the eighteen other rules: folder taiwan_00007_serie1 not present, not recounted")
sys.exit(bool(failed))
