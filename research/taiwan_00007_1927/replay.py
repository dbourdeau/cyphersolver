"""Recounts the figures of README.md from pairs_*.tsv. Exit code 1 if one differs.

    python replay.py

A group is <page><tens><units>. For a public number n: page = n // 100, tens and units = its last two digits (rules
named "-1" use n - 1). Every rule here renumbers these parts. Places on the forms are not published, so the additive
test is recounted only for item 005, where the period chosen was 1.
"""
import csv, random, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITEMS = "005 002 006 007 008 009 010 013".split()
RULE = {"005": "PAGE", "002": "SWAP-1", "006": "ORDER-1", "007": "ORDER-1", "008": "ORDER",
        "009": "ORDER-1", "010": "ORDER-1", "013": "PUBLIC"}  # chosen on the first half of each body
SEEN = set("不中軍行民")  # compared by eye before the protocol: out of the second test of 005
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


ALL, NUM = {}, {}
for i in ITEMS:
    with open(HERE / f"pairs_{i}.tsv", encoding="utf-8") as h:
        rows = list(csv.DictReader(h, delimiter="\t"))
    ALL[i] = [(r["group"], r["character"], r["part"], r["first_in_body"]) for r in rows]
    NUM.update({r["character"]: [int(x) for x in r["public_numbers"].split()] for r in rows})
BODY = {i: [r for r in ALL[i] if r[2] in ("choice", "held_out")] for i in ITEMS}


def minus(g, n):
    return "".join(str((int(a) - int(b)) % 10) for a, b in zip(g, f"{n:04d}"))


def plus(n, k):
    return "".join(str((int(a) + int(b)) % 10) for a, b in zip(f"{n:04d}", k))


def learn(rule, rows, num):
    v = defaultdict(Counter)
    for g, c, *_ in rows:
        if rule == "ADD1":
            for d in {minus(g, n) for n in num[c]}:
                v["key"][d] += 1
        elif rule == "PAGE":
            for p in {n // 100 for n in num[c] if f"{n % 100:02d}" == g[2:]}:
                v["p", p][g[:2]] += 1
        elif rule != "PUBLIC":
            m = num[c][0] - rule.endswith("-1")  # the first number listed is the one used for learning
            t, u = (g[2], g[3]) if rule[0] == "O" else (g[3], g[2])
            v["p", m // 100][g[:2]] += 1
            v["t", m // 10 % 10][t] += 1
            v["u", m % 10][u] += 1
    return {k: min(x, key=lambda z: (-x[z], z)) for k, x in v.items()}


def predict(rule, key, numbers):
    out = set()
    for n in numbers:
        if rule == "PUBLIC":
            out.add(f"{n:04d}")
        elif rule == "ADD1":
            out.add(plus(n, key["key"]))
        elif rule == "PAGE":
            if ("p", n // 100) in key:
                out.add(key["p", n // 100] + f"{n % 100:02d}")
        else:
            m = n - rule.endswith("-1")
            k = [("p", m // 100), ("t", m // 10 % 10), ("u", m % 10)]
            if all(x in key for x in k):
                p, t, u = (key[x] for x in k)
                out.add(p + (t + u if rule[0] == "O" else u + t))
    return out


def score(rule, key, rows, num=NUM):
    z = [(g, predict(rule, key, num[c])) for g, c, *_ in rows]
    z = [(g, s) for g, s in z if s]
    return sum(g in s for g, s in z), len(z)


def shuffles(rule, train, test, chars):
    """Best of 200: public numbers exchanged among the characters of the body, the rule learned again."""
    rnd, best, chars = random.Random(700005), 0, sorted(chars)
    for _ in range(200):
        q = chars[:]
        rnd.shuffle(q)
        num = {a: NUM[b] for a, b in zip(chars, q)}
        a, n = score(rule, learn(rule, train, num), test, num)
        best = max(best, a / n if n else 0)
    return round(best, 3)


def same(rows, a, b):
    d = defaultdict(list)
    for r in rows:
        d[r[a]].append(r[b])
    pairs = [x == y for v in d.values() for i, x in enumerate(v) for y in v[:i]]
    return sum(pairs), len(pairs)


def halves(i):
    return [r for r in BODY[i] if r[2] == "choice"], [r for r in BODY[i] if r[2] == "held_out"]


a, b = halves("005")
check("005 MAIN TEST, additive key, period 1", score("ADD1", learn("ADD1", a, NUM), b), (19, 79))
check("005   best of 200 shuffles", shuffles("ADD1", a, b, {r[1] for r in BODY["005"]}), 0.013)
SECOND = {"005": ((28, 30), 0.0), "002": ((13, 20), 0.0), "006": ((28, 36), 0.04), "007": ((21, 28), 0.037),
          "008": ((2, 7), 0.111), "009": ((1, 2), 0.0), "010": ((5, 9), 0.0), "013": ((17, 19), 0.158)}
for i in ITEMS:
    a, b = halves(i)
    known = {r[1] for r in a} | (SEEN if i == "005" else set())
    test = [r for r in b if r[3] == "yes" and r[1] not in known]
    check(f"{i} second half, characters not seen before, {RULE[i]}", score(RULE[i], learn(RULE[i], a, NUM), test), SECOND[i][0])
    check(f"{i}   best of 200 shuffles", shuffles(RULE[i], a, test, {r[1] for r in BODY[i]}), SECOND[i][1])
SAME = {"005": ((54, 54), (54, 57)), "002": ((43, 45), (43, 49)), "006": ((28, 28), (28, 32)), "007": ((79, 79), (79, 86)),
        "008": ((16, 16), (16, 19)), "009": ((8, 9), (8, 8)), "010": ((5, 5), (5, 5)), "013": ((6, 7), (6, 7))}
for i in ITEMS:
    check(f"{i} same group -> same character, and the reverse", (same(BODY[i], 0, 1), same(BODY[i], 1, 0)), SAME[i])
MOVE = {("005", "002"): (0, 76), ("005", "006"): (0, 82), ("002", "006"): (0, 67), ("005", "007"): (0, 78),
        ("007", "008"): (30, 46), ("002", "009"): (0, 22), ("013", "010"): (0, 65), ("002", "010"): (0, 53)}
for (s, t), want in MOVE.items():
    check(f"rule of {s} on {t}", score(RULE[s], learn(RULE[s], BODY[s], NUM), [r for r in BODY[t] if r[3] == "yes"]), want)
d = {r[0]: r[1] for r in BODY["007"]}
hit = [d[r[0]] == r[1] for r in BODY["008"] if r[0] in d]
check("places of 008 whose group is also in 007, same character", (sum(hit), len(hit)), (25, 25))
PUBLIC = {"005": (0, 157), "002": (0, 127), "006": (3, 132), "007": (3, 150), "008": (0, 67), "009": (0, 38), "010": (0, 70), "013": (42, 47)}
for i in ITEMS:
    check(f"{i} body, public code without key", score("PUBLIC", {}, BODY[i]), PUBLIC[i])

# Written after the measures, on all the material: exploratory.
FORM = {
    "002": (lambda p: 66 + p if p < 10 else (75 - p) % 100, "9358614027", "8635190472", True),
    "006": (lambda p: p + (31 if p < 39 else 51 if p < 49 else -39 if p < 70 else 11), "7650198423", "3248910567", False),
    "007": (lambda p: (41, 40, 21, 60, 61, 80, 81, 99)[p // 10] + (-1) ** (p // 10) * (p % 10), "0975324681", "6853914027", False),
    "010": (lambda p: (54 if p < 46 else 144) - p, "4706253198", "3519287460", False),
}


def formula(item, n):
    page, tens, units, swap = FORM[item]
    m = n - 1
    if m // 100 > 79:
        return None
    t, u = tens[m // 10 % 10], units[m % 10]
    return f"{page(m // 100):02d}" + (u + t if swap else t + u)


FITS = {("002", "002"): (111, 127), ("006", "006"): (116, 132), ("007", "007"): (130, 150), ("007", "008"): (48, 67),
        ("010", "010"): (59, 70)}
for (f, i), want in FITS.items():
    got = sum(any(formula(f, n) == r[0] for n in NUM[r[1]]) for r in BODY[i]), len(BODY[i])
    check(f"exploratory formula {f} on the body of {i}", got, want)
sys.exit(bool(failed))
