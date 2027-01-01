"""Recounts the figures of README.md from pairs.tsv and key.tsv. Exit code 1 if one differs.

    python replay.py

A group agrees when every settled digit is the one the rule gives for a public number of its character.
Of the 30 rules tried, five are written here. The order of the groups is not published, so the additive key is not
recounted, nor is the choice of one form among 18. The shuffles use their own seed: the best one can differ a little.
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


START = (41, 40, 21, 60, 61, 80, 81, 99)
RULES = {
    "public code": lambda n: f"{n:04d}",
    "東密": make(lambda p: None if p > 79 else START[p // 10] + (p % 10 if p // 10 % 2 == 0 else -(p % 10)), "0975324681", "6853914027"),
    "師密": make(lambda p: 99 - p if p < 20 else p - 19, "0759368142", "1357924680"),
    "戰密": make(lambda p: p // 9 * 10 + p % 9 + 1 if p >= 9 else 9 - p, "0759368142", "0975324681"),
    "希密": make(lambda p: p + 1 if p % 2 == 0 else p - 1, "5687901324", "1234567890"),
}
P = rows(HERE / "pairs.tsv")
ints = lambda s: [int(x) for x in s.split()]
for r in P:
    r["k"], r["d"] = int(r["places"]), 4 - r["group"].count("?")
    r["c"], r["n"] = r["character"], ints(r["public_numbers"])
    r["rc"], r["rn"] = r["realigned_character"] or r["c"], ints(r["realigned_public_numbers"]) or r["n"]
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(ints(r["code"]))
check("public numbers found in the public tables", all(public[r["c"]] <= set(r["n"]) and public[r["rc"]] <= set(r["rn"]) for r in P), True)
fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))


def score(f, items):
    """items: (group, numbers, weight). Agreements, and cases for which the rule gives a group."""
    k = n = 0
    for g, numbers, w in items:
        out = [x for x in map(f, numbers) if x]
        n += w * bool(out)
        k += w * any(fits(g, x) for x in out)
    return k, n


def best(f, items):
    rnd, numbers, top = random.Random(1), [i[1] for i in items], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        top = max(top, score(f, [(i[0], n, 1) for i, n in zip(items, numbers)])[0])
    return top / len(items)


def learn(items):
    """Page, tens and units tables of n - 1, by majority (the smaller value on a tie)."""
    v = defaultdict(Counter)
    for g, numbers, w in items:
        for n in numbers:
            m = n - 1
            for k, z in ((("p", m // 100), g[:2]), (("t", m // 10 % 10), g[2]), (("u", m % 10), g[3])):
                if "?" not in z:
                    v[k][z] += w
    key = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def f(n):
        m = n - 1
        k = ("p", m // 100), ("t", m // 10 % 10), ("u", m % 10)
        return "".join(key[z] for z in k) if m >= 0 and all(z in key for z in k) else None
    return f


one = lambda X: [(r["group"], r["n"], 1) for r in X]
every = lambda X: [(r["group"], r["n"], r["k"]) for r in X]
body = lambda item, title=True: [r for r in P if r["item"] == item and r["d"] >= 3 and (r["part"] == "body" or title and r["part"] == "title")]
WANT = {"048": (103, {}), "054": (84, {"public code": 5})}
for item, (n, some) in WANT.items():
    E = [r for r in body(item) if r["case"] == "1"]
    check(f"{item}, one case for each character", (len(E), len({r["c"] for r in E})), (n, n))
    for name, f in RULES.items():
        check(f"{item}, main measure, {name}", score(f, one(E)), (some.get(name, 0), n))
    print("     public code, best of 200 shuffles %.3f" % best(RULES["public code"], one(E)))
E = [r for r in P if r["item"] == "054" and r["part"] == "title" and r["case"] == "1"]
check("054, the five agreements stand in the title before the signature", score(RULES["public code"], one(E)), (5, 5))
for item, part, want in (("048", "address", (16, 17)), ("048", "signature", (4, 5)), ("054", "address", (18, 20)), ("054", "signature", (5, 6))):
    check(f"{item}, public code, {part}", score(RULES["public code"], every(r for r in P if r["item"] == item and r["part"] == part and r["d"] >= 3)), want)

for item, want in (("048", (18, 25)), ("054", (8, 20))):
    X = body(item)
    half1 = [r for r in X if r["half"] == "1"]
    seen = {r["c"] for r in half1}
    new = [r for r in X if r["case"] == "1" and r["c"] not in seen]
    check(f"{item}, tables of its first half on new characters of the second", score(learn(every(half1)), one(new)), want)

S = body("048")
F, seen = learn(every(S)), {r["c"] for r in S}
new = [r for r in body("054") if r["case"] == "1" and r["c"] not in seen]
check("tables of 048 on new characters of 054, as planned", score(F, one(new)), (35, 52))
print("     best of 200 shuffles, tables kept %.3f" % best(F, one(new)))
check("  the same without the title (after the measure)", score(F, one(r for r in new if r["part"] == "body")), (35, 48))
X = [r for r in body("054", False) if r["realigned_case"] == "1" and r["rc"] not in seen]
check("  the same with the two runs put back on their groups (after the measure)", score(F, [(r["group"], r["rn"], 1) for r in X]), (41, 47))

K = defaultdict(dict)
for r in rows(HERE / "key.tsv"):
    K[r["part"]][int(r["public"])] = r["written"]
tens, units = ("".join(K[t][i] for i in range(10)) for t in ("tens", "units"))
check("key.tsv, units: the table of 東密", units, "6853914027")
tail = lambda n: "??" + tens[(n - 1) // 10 % 10] + units[(n - 1) % 10]
last = lambda X: [("??" + g[2:], n, w) for g, n, w in X if "?" not in g[2:]]
N = [r for r in body("054", False) if r["case"] == "1" and r["c"] not in {x["c"] for x in P if x["item"] == "048" and x["part"] == "body"}]
check("tens and units of 048 on new characters of 054", score(tail, last(one(N))), (47, 59))
key = make(lambda p: int(K["page"][p]) if p in K["page"] else None, tens, units)
R = [(r["group"], r["rn"], r["k"]) for r in body("054", False)]
check("key.tsv on the pairs it was made from, 048 (not a proof)", score(key, every(S)), (118, 128))
check("key.tsv on the pairs it was made from, 054 realigned (not a proof)", score(key, R), (80, 91))
both = [r for r in rows(HERE / "key.tsv") if r["part"] == "page" and r["places_048"] != "0" and r["places_054"] != "0"]
check("pages in the table; same value in both telegrams", (len(K["page"]), len(both)), (62, 37))
sys.exit(bool(failed))
