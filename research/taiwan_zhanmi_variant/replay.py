"""Recounts the main figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Not recounted, because they need the order of the places or data that are not here: misses on neighbouring places,
concentration by line of the sheet, the simulated variants, the telegrams of 何應欽.
The shuffles use the seed of the measure but another order of the rows, so the best one can differ a little.
"""
import csv, random, sys
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
TENS, UNITS = "0759368142", "0975324681"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def split(n):
    m = n - 1
    return m // 100, m // 10 % 10, m % 10


def page_of(p):
    return f"{p // 9}{p % 9 + 1}" if p >= 9 else f"0{9 - p}"


def rule(n, kind=None, new=None):
    """The known rule of 戰密; `new` holds the lines replaced by a learned variant of the given kind."""
    p, t, u = split(n)
    if p > 89:
        return None
    new, b, head = new or {}, p // 9, page_of(p)
    if kind == "block":
        head = new.get(b, head[0]) + head[1]
    if kind == "page":
        head = new.get(p, head)
    a, c = (("T", b, t), ("U", b, u)) if kind == "tables by block" else (("T", t), ("U", u))
    return head + new.get(a, TENS[t]) + new.get(c, UNITS[u])


fits = lambda g, w: w is not None and all(a in ("?", b) for a, b in zip(g, w))
agrees = lambda r, f=rule, numbers=None: any(fits(r["group"], f(n)) for n in (numbers or r["n"]))
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"] = [int(x) for x in r["public_numbers"].split()], int(r["places"])
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
# Variant forms are written as one character, so a row can also hold the numbers of a variant; 為 stands for 爲 of the tables.
check("each character has one of its public numbers", all(public[r["character"].replace("為", "爲")] & set(r["n"]) for r in P), True)
ITEM = {i: [r for r in P if r["item"] == i] for i in ("014", "015", "017")}
CASE = {i: [r for r in X if r["case"] == "1"] for i, X in ITEM.items()}


def nearest(r):
    return min((sum(a not in ("?", b) for a, b in zip(r["group"], rule(n))), n) for n in r["n"])


def measure(X, f):
    rnd, numbers, best = random.Random(2612), [r["n"] for r in X], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(agrees(r, f, n) for r, n in zip(X, numbers)))
    k = sum(agrees(r, f) for r in X)
    return k, len(X), best, k / len(X) >= .85 and k / len(X) >= best / len(X) + .30


def learn(kind, X):
    """A line is replaced when more characters support the new value than the known one (minimum below)."""
    votes = defaultdict(lambda: defaultdict(set))
    for r in X:
        g = r["group"]
        for n in r["n"]:
            w, (p, t, u) = rule(n), split(n)
            b = p // 9
            if kind == "page" and "?" not in g[:2] and fits(g[2:], w[2:]):
                votes[p][g[:2]].add(r["character"])
            if kind == "block" and g[0] != "?" and fits(g[1:], w[1:]):
                votes[b][g[0]].add(r["character"])
            if kind.startswith("tables"):
                by = kind == "tables by block"
                if g[2] != "?" and fits(g[:2] + g[3], w[:2] + w[3]):
                    votes[("T", b, t) if by else ("T", t)][g[2]].add(r["character"])
                if g[3] != "?" and fits(g[:3], w[:3]):
                    votes[("U", b, u) if by else ("U", u)][g[3]].add(r["character"])
    least = {"page": 2, "block": 3, "tables": 3, "tables by block": 2}[kind]
    out = {}
    for line, d in votes.items():
        known = page_of(line) if kind == "page" else str(line) if kind == "block" else (TENS if line[0] == "T" else UNITS)[line[-1]]
        v = min(d, key=lambda z: (-len(d[z]), z))
        if v != known and len(d[v]) >= least and len(d[v]) > len(d.get(known, ())):
            out[line] = v
    return out


print("\nKnown rule")
for i, want in (("014", (79, 96, False)), ("015", (182, 209, True)), ("017", (93, 135, False))):
    k, n, best, passed = measure(CASE[i], rule)
    check(f"{i}, cases, passed", (k, n, passed), want)
    print(f"     {k / n:.3f}, best of 200 shuffles {best / n:.3f}")

print("\nThe eight trials: learned on one sheet, tried on the other")
for a, b in (("014", "017"), ("017", "014")):
    for kind in ("page", "block", "tables", "tables by block"):
        new = learn(kind, ITEM[a])
        f = lambda n: rule(n, kind, new)
        check(f"{a} -> {b}, {kind}, lines learned", new, {52: "55"} if (a, kind) == ("017", "page") else {})
        k, n, best, passed = measure(CASE[b], f)
        check(f"{a} -> {b}, {kind}", (k, n, passed), (79, 96, False) if b == "014" else (93, 135, False))
        check(f"{a} -> {b}, {kind}, control on 015", measure(CASE["015"], f)[0], 177 if new else 182)

print("\nWhat the misses look like")
WANT = {
    "014": ({1: 7, 2: 3, 3: 6, 4: 1}, [10, 9, 10, 6], (25, 27), (2, 5), (40, 43), 0, 3),
    "015": ({1: 13, 2: 6, 3: 3, 4: 5}, [9, 10, 18, 17], (78, 86), (30, 36), (169, 193), 0, 0),
    "017": ({1: 30, 2: 4, 3: 5, 4: 3}, [15, 16, 19, 15], (80, 106), (20, 21), (59, 83), 7, 1),
}
for i, (digits, position, page, other, same, one, slid) in WANT.items():
    E, M = CASE[i], [r for r in CASE[i] if not agrees(r)]
    check(f"{i}, misses by digits in conflict", dict(sorted(Counter(nearest(r)[0] for r in M).items())), digits)
    wrong = [(j, rule(nearest(r)[1])[j], r["group"][j], nearest(r)[0]) for r in M for j in range(4) if r["group"][j] not in ("?", rule(nearest(r)[1])[j])]
    check(f"{i}, wrong digits by position", [sum(w[0] == j for w in wrong) for j in range(4)], position)
    pg = lambda r: split(nearest(r)[1])[0]
    Y = [agrees(s) for r in M for s in E if s is not r and pg(s) == pg(r)]
    check(f"{i}, other characters on the page of a miss", (sum(Y), len(Y)), page)
    k = n = 0
    for c in {r["character"] for r in ITEM[i] if not agrees(r)}:
        X = [r for r in ITEM[i] if r["character"] == c]
        n += sum(r["k"] for r in X) - 1
        k += sum(r["k"] for r in X if agrees(r))
    check(f"{i}, other places of a character that misses", (k, n), other)
    S = [r for r in E if r["reader1"] == r["reader2"] and "?" not in r["reader1"] and len(r["reader1"]) == 4]
    check(f"{i}, both readers wrote the same whole group", (sum(map(agrees, S)), len(S)), same)
    check(f"{i}, misses where one reader's own group fits the rule", sum(any(len(g) == 4 and g.count("?") < 2 and any(fits(g, rule(n)) for n in r["n"]) for g in (r["reader1"], r["reader2"])) for r in M), one)
    slip = lambda g, w: (g[3] == "?" and fits(g[:3], w[1:])) or (g[0] == "?" and fits(g[1:], w[:3])) or ("?" not in g and (g[:3] == w[1:] or g[1:] == w[:3]))
    check(f"{i}, misses that fit once slid one place inside the group", sum(any(slip(r["group"], rule(n)) for n in r["n"]) for r in M), slid)
    single = [w for w in wrong if w[3] == 1]
    print("     one-digit misses, digit copied:", dict(Counter(w[2] for w in single).most_common(3)))
sys.exit(bool(failed))
