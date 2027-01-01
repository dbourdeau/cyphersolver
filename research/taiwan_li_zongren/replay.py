"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

Of the 27 names of rules tried, five are written here; the others gave 0 or 1 and are not recounted. The choice of one form
among ten on the first half is not recounted, only the form chosen. The shuffles use their own seed, so the best one can
differ a little from the figure of the measure.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def make(page, tens, units):
    """n - 1 is split into page (hundreds), tens and units; each part is renumbered."""
    def f(n):
        m = n - 1
        a = page(m // 100) if m >= 0 else None
        return None if a is None or not 0 <= a <= 99 else f"{a:02d}{tens[m // 10 % 10]}{units[m % 10]}"
    return f


def page_039(p):
    for a, b, c in ((0, 9, 31), (10, 18, 91), (19, 28, 51), (29, 38, 41), (39, 48, 21), (49, 57, 12), (58, 67, 81), (68, 77, 1)):
        if a <= p <= b:
            return c + p - a


DONG = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "東密": make(lambda p: None if p > 78 else DONG[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "00007-039": make(page_039, "4706253198", "0975324681"),
    "public code": lambda n: f"{n:04d}",
}
P = rows(HERE / "pairs.tsv")
NUM = {}
for r in P:
    r["k"], r["d"] = int(r["places"]), 4 - r["group"].count("?")
    NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))


def score(f, places, num=NUM, weight=False):
    k = n = 0
    for r in places:
        out = [w for w in map(f, num[r["character"]]) if w]
        w = r["k"] if weight else 1
        n += w * bool(out)
        k += w * any(fits(r["group"], x) for x in out)
    return k, n


def shuffled(places):
    rnd, cs = random.Random(1), sorted({r["character"] for r in places})
    for _ in range(200):
        q = cs[:]
        rnd.shuffle(q)
        yield {a: NUM[b] for a, b in zip(cs, q)}


def learn(places, parity, num=NUM):
    """Page, tens and units tables of n - 1, by majority; with parity, tens and units have one table for even pages, one for odd."""
    v = defaultdict(Counter)
    for r in places:
        m, g = num[r["character"]][0] - 1, r["group"]
        x = m // 100 % 2 if parity else 0
        if "?" not in g[:2]:
            v["p", m // 100][g[:2]] += r["k"]
        for k, z in ((("t", x, m // 10 % 10), g[2]), (("u", x, m % 10), g[3])):
            if z != "?":
                v[k][z] += r["k"]
    key = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def rule(n):
        m = n - 1
        x = m // 100 % 2 if parity else 0
        k = ("p", m // 100), ("t", x, m // 10 % 10), ("u", x, m % 10)
        return "".join(key[z] for z in k) if m >= 0 and all(z in key for z in k) else None
    return rule


public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("public numbers found in the public tables", all(public[c] <= set(n) for c, n in NUM.items()), True)

WANT = {"00026-026": {"師密": (73, 94), "東密": (0, 94), "戰密": (0, 94), "00007-039": (0, 93), "public code": (0, 94)},
        "00005-039": {"師密": (0, 102), "東密": (0, 102), "戰密": (0, 102), "00007-039": (0, 102), "public code": (0, 102)}}
HALF = {"00026-026": (0, (18, 28)), "00005-039": (1, (21, 22))}
for item in WANT:
    body = [r for r in P if r["item"] == item and r["half"] in ("1", "2")]
    cases = [r for r in body if r["case"] == "1"]
    check(f"{item}, one case per character", len(cases) == len({r["character"] for r in cases}), True)
    for name, f in RULES.items():
        check(f"{item}, rule of {name}", score(f, cases), WANT[item][name])
    f = RULES["師密"]
    if item == "00026-026":
        print("     best of 200 shuffles %.3f" % max(score(f, cases, z)[0] / len(cases) for z in shuffled(body)))
        check(f"{item}, 師密, every place", score(f, body, weight=True), (99, 123))
        miss = [r for r in cases if not score(f, [r])[0]]
        off = Counter(min(sum(a not in ("?", b) for a, b in zip(r["group"], f(n))) for n in NUM[r["character"]] if f(n)) for r in miss)
        check(f"{item}, misses by number of digits that differ", dict(sorted(off.items())), {1: 11, 2: 2, 3: 4, 4: 4})
    parity, want = HALF[item]
    first, second = [r for r in body if r["half"] == "1"], [r for r in cases if r["half"] == "2"]
    check(f"{item}, tables learned on the first half, new characters of the second", score(learn(first, parity), second), want)
    best = 0
    for z in shuffled(body):
        k, n = score(learn(first, parity, z), second, z)
        best = max(best, k / max(n, 12))
    print("     best of 200 shuffles %.3f" % best)
plain = RULES["public code"]
for item, part, want in (("00026-026", "address", (13, 13)), ("00026-026", "signature", (3, 4)), ("00005-039", "address", (5, 6)), ("00005-039", "signature", (4, 5))):
    check(f"{item}, public code, {part}", score(plain, [r for r in P if r["item"] == item and r["part"] == part and r["d"] >= 3], weight=True), want)

K = defaultdict(dict)
for r in rows(HERE / "key.tsv"):
    K[r["part"]][int(r["public"])] = r["written"]
line = lambda part: "".join(K[part][i] for i in range(10))
check("key.tsv, tens: the table of 00007-039", line("tens"), "4706253198")
check("key.tsv, units of odd pages: the units table of 東密", line("units, odd page"), "6853914027")
check("key.tsv, units of even pages", line("units, even page"), "9812763450")
check("key.tsv, pages", len(K["page"]), 52)


def dang(n):
    p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
    return K["page"].get(p) and K["page"][p] + K["tens"][t] + K["units, odd page" if p % 2 else "units, even page"][u]


body = [r for r in P if r["item"] == "00005-039" and r["half"] in ("1", "2")]
check("key.tsv on the pairs it was made from (not a proof)", score(dang, body, weight=True), (108, 119))
pages = lambda r: {(n - 1) // 100 for n in NUM[r["character"]]}
for what, part, places, want in (("tens", 2, body, (111, 119)), ("units, odd pages", 3, [r for r in body if all(p % 2 for p in pages(r))], (53, 56))):
    table = "4706253198" if part == 2 else "6853914027"
    X = [r for r in places if r["group"][part] != "?"]
    hit = lambda num: sum(r["k"] for r in X if any(table[(n - 1) // (10 if part == 2 else 1) % 10] == r["group"][part] for n in num[r["character"]]))
    check(f"00005-039, {what}, borrowed table {table}", (hit(NUM), sum(r["k"] for r in X)), want)
    print("     best of 200 shuffles", max(hit(z) for z in shuffled(X)))
sys.exit(bool(failed))
