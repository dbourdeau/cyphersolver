"""Recounts the figures of README.md from pairs.tsv, best shuffles included. Exit code 1 if one differs.

    python replay.py          the checks
    python replay.py -v       and the places that do not agree with the item's own rule

A place is evaluable when its character and at least three digits are settled. It agrees when every visible digit is the
one foretold. A character counts once, at its earliest evaluable place.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path

from rules import OWN, RULES

HERE = Path(__file__).resolve().parent
ITEMS = sorted(OWN)
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


NUM, BODY = {}, {i: [] for i in ITEMS}
with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    for r in csv.DictReader(h, delimiter="\t"):
        NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
        if r["part"] == "body":
            BODY[r["item"]].append(r)


def fits(group, wanted):
    return all(a in ("?", b) for a, b in zip(group, wanted))


def score(rule, places, num=NUM):
    """(agree, places the rule says something about)"""
    k = n = 0
    for r in places:
        out = [g for g in map(rule, num[r["character"]]) if g]
        n += bool(out)
        k += any(fits(r["group"], g) for g in out)
    return k, n


def shuffled(characters):
    """200 exchanges of the public numbers among the characters."""
    rnd, characters = random.Random(700007), sorted(set(characters))
    for _ in range(200):
        q = characters[:]
        rnd.shuffle(q)
        yield {a: NUM[b] for a, b in zip(characters, q)}


chars = lambda places: [r["character"] for r in places]
rate = lambda s: s[0] / s[1] if s[1] else 0


def verdict(s, best):
    return "no verdict" if s[1] < 12 else "passed" if rate(s) >= 0.85 and rate(s) >= best + 0.30 else "failed"


def fixed(rule, places, body):
    s = score(rule, places)
    best = max(rate(score(rule, places, num)) for num in shuffled(chars(body)))
    return s, round(best, 3), verdict(s, best)


# --- rules learned here: a form is (order, minus one, tables by parity of the page)
FORMS = [("same", 0, 0), ("same", 1, 0)] + [(o, e, p) for o in ("tens-units", "units-tens") for e in (0, 1) for p in (0, 1)]


def learn(form, places, num=NUM):
    order, less, parity = form
    v = defaultdict(Counter)
    for r in places:
        g, ns = r["group"], num[r["character"]]
        if order == "same":
            for m in {n - less for n in ns}:
                if "?" not in g[:2] and fits(g[2:], f"{m % 100:02d}"):
                    v["p", m // 100][g[:2]] += 1
            continue
        m = ns[0] - less
        h = m // 100 % 2 if parity else 0
        t, u = (g[2], g[3]) if order == "tens-units" else (g[3], g[2])
        if "?" not in g[:2]:
            v["p", m // 100][g[:2]] += 1
        if t != "?":
            v["t", h, m // 10 % 10][t] += 1
        if u != "?":
            v["u", h, m % 10][u] += 1
    key = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def rule(n):
        m = n - less
        if m < 0:
            return None
        p, h = m // 100, m // 100 % 2 if parity else 0
        if order == "same":
            return key["p", p] + f"{m % 100:02d}" if ("p", p) in key else None
        k = ("p", p), ("t", h, m // 10 % 10), ("u", h, m % 10)
        if any(x not in key for x in k):
            return None
        a, t, u = (key[x] for x in k)
        return a + (t + u if order == "tens-units" else u + t)
    return rule


def left_out(form, places):
    """Agreements when each character is foretold from the others."""
    return sum(score(learn(form, [r for r in places if r["character"] != c]), [r for r in places if r["character"] == c])[0]
               for c in set(chars(places)))


def learned(form, train, test, body):
    s = score(learn(form, train), test)
    best = max(rate(score(learn(form, train, num), test, num)) for num in shuffled(chars(body)))
    return s, round(best, 3), verdict(s, best)


# (1) the twenty rules, untouched
passed, high = [], {}
for i in ITEMS:
    distinct = [r for r in BODY[i] if r["first_place"] == "yes"]
    top = 0
    for name, rule in RULES.items():
        s, best, v = fixed(rule, distinct, BODY[i])
        if name == OWN[i]:
            high[i] = (s, best)
        else:
            top = max(top, s[0])
        if name != OWN[i] or i in ("008", "013"):
            passed += [(i, name)] * (v == "passed")
    check(f"{i}: most characters explained by any rule not written for it", top, {"005": 1, "006": 1, "007": 1, "008": 1, "009": 1, "010": 1, "013": 1}.get(i, 0))
check("rules that pass on an item they were not written on", passed, [("013", "public code")])
OWN_WANT = {"002": ((80, 92), 0.054), "005": ((113, 128), 0.047), "006": ((87, 103), 0.039), "007": ((130, 157), 0.032),
            "008": ((71, 93), 0.043), "009": ((51, 62), 0.065), "010": ((55, 66), 0.061), "013": ((104, 122), 0.033)}
for i in ITEMS:
    check(f"{i}: rule of {OWN[i]}, best shuffle", high[i], OWN_WANT[i])

# (2) the item's own rule at the places not settled before
NEW = {"002": (7, 8), "005": (2, 2), "006": (2, 4), "007": (4, 7), "008": (3, 5), "009": (4, 7), "010": (0, 0), "013": (12, 13)}
for i in ITEMS:
    places = [r for r in BODY[i] if r["new_place"] == "first"]
    s, best, v = fixed(RULES[OWN[i]], places, BODY[i])
    check(f"{i}: new places", (s, v), (NEW[i], "passed" if i == "013" else "no verdict"))

# (3) a rule learned on the earlier half, measured on the characters met only in the later half
TU = ("tens-units", 1, 0)
HALF = {"002": (("units-tens", 1, 0), ((16, 18), 0.0, "passed")), "005": (("same", 0, 0), ((35, 38), 0.0, "passed")),
        "006": (TU, ((27, 32), 0.034, "failed")), "007": (TU, ((32, 42), 0.028, "failed")), "008": (TU, ((12, 19), 0.083, "failed")),
        "009": (TU, ((11, 15), 0.133, "failed")), "010": (TU, ((6, 10), 0.0, "no verdict"))}
for i, want in HALF.items():
    train = [r for r in BODY[i] if r["half"] == "1"]
    test = [r for r in BODY[i] if r["half"] == "2" and r["first_place"] == "yes"]
    counts = {f: left_out(f, train) for f in FORMS}
    form = max(FORMS, key=lambda f: counts[f])
    check(f"{i}: form chosen on the earlier half, later half", (form, learned(form, train, test, BODY[i])), want)

# (4) 007 and 008
a, b = BODY["007"], BODY["008"]
groups = defaultdict(Counter)
for r in a:
    groups[r["character"]][r["group"]] += 1
digits = lambda g: sum(x != "?" for x in g)
usual = {c: min(v, key=lambda z: (-digits(z), -v[z], z)) for c, v in groups.items()}


def alike(g, h):
    return all(x == y or "?" in (x, y) for x, y in zip(g, h)) and sum("?" not in (x, y) for x, y in zip(g, h)) >= 2


common = [r for r in b if r["first_place"] == "yes" and r["character"] in usual]
s = sum(alike(r["group"], usual[r["character"]]) for r in common), len(common)
rnd, best, cs = random.Random(700007), 0, sorted(usual)
for _ in range(200):
    q = cs[:]
    rnd.shuffle(q)
    z = dict(zip(cs, q))
    best = max(best, sum(alike(r["group"], usual[z[r["character"]]]) for r in common) / len(common))
check("007 and 008: same character, same number", (s, round(best, 3), verdict(s, best)), ((41, 53), 0.057, "failed"))
other = [r for r in b if r["first_place"] == "yes" and r["character"] not in usual]
check("007 to 008: tables learned on 007 alone, characters not in 007", learned(TU, a, other, a + b), ((22, 34), 0.03, "failed"))
whole = defaultdict(set)
for r in a:
    if "?" not in r["group"]:
        whole[r["group"]].add(r["character"])
s = [r["character"] in whole[r["group"]] for r in b if r["group"] in whole]
check("007 and 008 (afterwards): same whole number, same character", (sum(s), len(s)), (27, 27))

# afterwards: how many digits separate a place from the item's own rule
GAPS = {"002": (80, 4, 8), "005": (113, 11, 4), "006": (87, 9, 7), "007": (130, 17, 10), "008": (71, 20, 2), "009": (51, 9, 2),
        "010": (55, 9, 2), "013": (104, 11, 7)}
for i in ITEMS:
    c = Counter()
    for r in BODY[i]:
        out = [g for g in map(RULES[OWN[i]], NUM[r["character"]]) if g]
        if r["first_place"] == "yes" and out:
            d, g = min((sum(x not in ("?", y) for x, y in zip(r["group"], g)), g) for g in out)
            c[min(d, 2)] += 1
            if d and "-v" in sys.argv:
                print("    ", i, r["group"], r["character"], "rule:", g)
    check(f"{i}: characters with 0, 1, more digits off its own rule", (c[0], c[1], c[2]), GAPS[i])
sys.exit(bool(failed))
