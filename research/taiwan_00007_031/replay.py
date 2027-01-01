"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py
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


def top(counter):
    return min(counter, key=lambda k: (-counter[k], k))


def fits(group, wanted):
    return wanted is not None and all(a in ("?", b) for a, b in zip(group, wanted))


KEY = rows(HERE / "key.tsv")


def rule(number):
    """The rule found AFTER the measure."""
    page, tens, units = (number - 1) // 100, (number - 1) // 10 % 10, (number - 1) % 10
    return "%02d" % ((96 - page) % 100) + KEY[tens]["tens_odd_page" if page % 2 else "tens_even_page"] + KEY[units]["units"]


def learn(cells, parity):
    """page' = K - page, one table for the units, and one (parity False) or two (True) tables for the tens."""
    pages, tens, units = Counter(), defaultdict(Counter), defaultdict(Counter)
    for g, ns in cells:
        for n in ns:
            if n:
                p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
                pages[(int(g[:2]) + p) % 100] += 1
                tens[parity and p % 2, t][g[2]] += 1
                units[u][g[3]] += 1
    k, tens, units = top(pages), {a: top(b) for a, b in tens.items()}, {a: top(b) for a, b in units.items()}

    def predict(n):
        p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
        return "%02d" % ((k - p) % 100) + tens[parity and p % 2, t] + units[u] if n and (parity and p % 2, t) in tens and u in units else None
    return predict


def score(predict, cells):
    return sum(any(fits(g, predict(n)) for n in ns if n) for g, ns in cells)


known = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        known[r["character"]].update(r["code"].split())
pairs = rows(HERE / "pairs.tsv")
for r in pairs:
    if not known[r["character"]] <= set(r["public_numbers"].split()):
        check("public numbers of " + r["character"], r["public_numbers"], sorted(known[r["character"]]))


def cells(part, digits, **more):
    return [r for r in pairs if r["part"] == part and r["character"] != "?" and sum(c != "?" for c in r["group"]) >= digits
            and all(r[k] == v for k, v in more.items()) for _ in range(int(r["places"]))]


numbers = lambda rs: [(r["group"], [int(n) for n in r["public_numbers"].split()]) for r in rs if r["public_numbers"]]
check("places", sum(int(r["places"]) for r in pairs), 197)
check("address in the public code", sum(any(fits(r["group"], n) for n in r["public_numbers"].split()) for r in cells("address", 3)), 7)
for part, n in (("page2", 88), ("page3", 90)):
    c = numbers(cells(part, 3))
    check(part + ", public code as it is", (sum(any(fits(g, "%04d" % n) for n in ns) for g, ns in c), len(c)), (0, n))

p2, p3 = cells("page2", 4), cells("page3", 4)
table = defaultdict(Counter)
for r in p2:
    table[r["group"]][r["character"]] += 1
seen = [r for r in p3 if r["group"] in table]
check("(a) same number, same character", (sum(top(table[r["group"]]) == r["character"] for r in seen), len(seen)), (9, 10))
diff = lambda g, n: "".join(str((int(a) - int(b)) % 10) for a, b in zip(g, "%04d" % n))
key = top(Counter(d for g, ns in numbers(p2) for d in {diff(g, n) for n in ns}))
c = numbers(p3)
check("(b) additive key, period 1", (sum(any(diff(g, n) == key for n in ns) for g, ns in c), len(c)), (2, 80))
train, new = numbers(p2), numbers(cells("page3", 4, measured_c="yes"))
check("(c) rule fixed beforehand, one table for the tens", (score(learn(train, False), new), len(new)), (26, 60))

print("--- after the measure, exploratory")
two = learn(train, True)
check("two tables for the tens, learned on page 2: predictable", sum(any(two(n) for n in ns if n) for _, ns in new), 52)
check("two tables for the tens, learned on page 2: agree", score(two, new), 41)
for part, digits, want in (("page2", 4, (57, 67)), ("page3", 4, (64, 80)), ("page2", 3, (77, 88)), ("page3", 3, (72, 90))):
    c = numbers(cells(part, digits))
    check(f"rule of key.tsv, {part}, at least {digits} digits", (score(rule, c), len(c)), want)
    rnd, best, ns = random.Random(7031), 0, [n for _, n in c]
    for _ in range(200):
        rnd.shuffle(ns)
        best = max(best, score(rule, [(g, n) for (g, _), n in zip(c, ns)]))
    check("    best of 200 shuffles is below 10", best < 10, True)
sys.exit(bool(failed))
