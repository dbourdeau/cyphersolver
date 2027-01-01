"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

Places on the forms are not published. The figures here do not need them. The choice of the period of the additive key
does need them, so only the retained period (1) is recounted.
"""
import collections, csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def rows(name):
    with open(HERE / name, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


KEY = {(r["part"], r["page_parity"], r["public"]): r["code"] for r in rows("key.tsv")}


def encode(number):
    m = int(number) - 1
    page, tens, units = f"{m // 100:02d}", str(m // 10 % 10), str(m % 10)
    side = "odd" if m // 100 % 2 else "even"
    head = KEY.get(("page", side, page))
    return head and head + KEY["tens", side, tens] + KEY["units", side, units]


def fits(group, value):
    return value is not None and all(a in ("?", b) for a, b in zip(group, value))


# One entry per place: group, character, public numbers.
P = collections.defaultdict(list)
for r in rows("pairs.tsv"):
    P[r["item"], r["part"]] += [(r["group"], r["character"], r["public_numbers"].split())] * int(r["places"])
settled = lambda X, digits: [x for x in X if x[1] != "?" and 4 - x[0].count("?") >= digits]
body = lambda n: P[n, "body"]
TOLD = "電軍"      # two numbers of -035 had been told to us: left out of measure 2


def table(X):
    votes = collections.defaultdict(collections.Counter)
    for g, c, _ in settled(X, 4):
        votes[g][c] += 1
    return {g: min(v, key=lambda c: (-v[c], c)) for g, v in votes.items()}


def same_table(train, test, left_out, want, name):
    t = table(train)
    seen = [x for x in settled(test, 4) if x[0] in t and x[1] not in left_out]
    check(name + ", same number: same character", (sum(t[x[0]] == x[1] for x in seen), len(seen)), want)
    rnd, chars, best = random.Random(1927), [x[1] for x in seen], 0
    for _ in range(200):
        rnd.shuffle(chars)
        best = max(best, sum(t[x[0]] == c for x, c in zip(seen, chars)))
    check(name + ", passes both bars", want[0] / want[1] >= max(0.85, best / want[1] + 0.30), True)


def additive(train, test, left_out):
    minus = lambda g, n: "".join(str((int(a) - int(b)) % 10) for a, b in zip(g, n))
    votes = collections.Counter(k for g, _, ns in settled(train, 4) for k in {minus(g, n) for n in ns})
    key = min(votes, key=lambda k: (-votes[k], k))
    X = [x for x in settled(test, 4) if x[1] not in left_out]
    return sum(key in {minus(g, n) for n in ns} for g, _, ns in X), len(X)


check("groups in all", {n: sum(len(X) for (i, _), X in P.items() if i == n) for n in ("033", "034", "035")},
      {"033": 89, "034": 127, "035": 127})
same_table(body("034"), body("033"), "", (18, 19), "measure 1")
same_table(body("034") + body("033"), body("035"), TOLD, (29, 32), "measure 2")
check("measure 1, additive key", additive(body("034"), body("033"), ""), (0, 64))
check("measure 2, additive key", additive(body("034") + body("033"), body("035"), TOLD), (0, 105))
for n, want in (("033", [(7, 8), (1, 75), (4, 5)]), ("034", [(3, 4), (0, 112), (5, 5)]), ("035", [(7, 8), (0, 113), (4, 5)])):
    got = []
    for part in ("address", "body", "signature"):
        X = settled(P[n, part], 3)
        got.append((sum(any(fits(x[0], v) for v in x[2]) for x in X), len(X)))
    check(n + ", public code: address, body, signature", got, want)

rule = lambda x, ns=None: any(fits(x[0], encode(v)) for v in (ns or x[2]))
old = {x[1] for x in body("034") + body("033")}
test, new, known = settled(body("035"), 3), {}, {}
# A character on several places: the files keep no order, so a place that agrees counts first.
for x in sorted(test, key=lambda x: not rule(x)):
    if x[1] not in old and x[1] not in TOLD:
        new.setdefault(x[1], x)
both = settled(body("034") + body("033"), 3)
check("afterwards, rule on 034 + 033", (sum(map(rule, both)), len(both)), (161, 187))
check("afterwards, rule on 035", (sum(map(rule, test)), len(test)), (100, 113))
check("afterwards, rule on the characters of 035 not in 034 or 033", (sum(map(rule, new.values())), len(new)), (58, 65))
sys.exit(bool(failed))
