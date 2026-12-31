"""Recounts the main figures of README.md from pairs.tsv. Exit code 1 if one differs.

    python replay.py

Not recounted, because they need the order of the places or data that are not here: repeated misses, slides and
neighbours, disagreements between readers over all digits, simulated variants, permutations. The shuffles and the random
lists of confusions use the seeds of the measure on another order of rows, so their figures can differ a little; they are
printed, and only the verdict is checked.
"""
import csv, random, sys
from collections import Counter, defaultdict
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


page_of = lambda p: f"{p // 9}{p % 9 + 1}" if p >= 9 else f"0{9 - p}"


def rule(n):
    """The frozen rule of 戰密: n - 1 is page, tens, units."""
    p, t, u = (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
    return page_of(p) + TENS[t] + UNITS[u]


fits = lambda g, w: all(a in ("?", b) for a, b in zip(g, w))
wrong = lambda g, w: [(j, w[j], g[j]) for j in range(4) if g[j] not in ("?", w[j])]
agrees = lambda r: any(fits(r["group"], rule(n)) for n in r["n"])
nearest = lambda r: min((len(wrong(r["group"], rule(n))), n) for n in r["n"])
P = rows(HERE / "pairs.tsv")
for r in P:
    r["n"], r["k"] = [int(x) for x in r["public_numbers"].split()], int(r["places"])
FORMS = str.maketrans("為淸啟", "爲清啓")     # three forms that the public tables print otherwise
public = defaultdict(set)
for name in ("cn.csv", "tw.csv"):
    for r in rows(SUN / name, ","):
        public[r["character"]].update(int(x) for x in r["code"].split())
check("each character has one of its public numbers", all(public[r["character"].translate(FORMS)] & set(r["n"]) for r in P), True)

SCORES = """00010-004 1 90 97|00002-051 1 32 33|00009-032 1 111 124|00009-037 1 34 36|00011-006 1 79 91|00011-015 1 182 209|
00026-020 1 31 32|00002-042 2 23 34|00002-047 2 33 43|00009-022 1 105 139|00011-007 1 88 118|00011-009 1 39 58|00011-014 1 79 96|
00011-017 1 93 135|00010-010 1 58 69|00009-023 1 36 42|00002-045 2 4 6|00011-006 2 80 92|00009-023 2 40 49|00002-042 1 20 28|00002-047 1 28 38"""
print("The frozen rule, item by item")
for line in SCORES.replace("\n", "").split("|"):
    item, copy, k, n = line.split()
    E = [r for r in P if (r["item"], r["copy"], r["case"]) == (item, copy, "1")]
    check(f"{item}, copy {copy}", (sum(map(agrees, E)), len(E)), (int(k), int(n)))

SET = {s: [r for r in P if r["set"] == s] for s in ("failed H", "failed L", "passed", "other")}
CASES = {s: [r for r in X if r["case"] == "1"] for s, X in SET.items()}


def learn_variant(kind, X):
    votes, items = defaultdict(lambda: defaultdict(set)), defaultdict(set)
    for r in X:
        g = r["group"]
        for n in r["n"]:
            w, p, t, u = rule(n), (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10
            b, by = p // 9, kind == "tables by block"
            new = []
            if kind == "page" and "?" not in g[:2] and fits(g[2:], w[2:]):
                new = [(p, g[:2])]
            if kind == "block" and g[0] != "?" and fits(g[1:], w[1:]):
                new = [(b, g[0])]
            if kind.startswith("tables"):
                if g[2] != "?" and fits(g[:2] + g[3], w[:2] + w[3]):
                    new.append((("T", b, t) if by else ("T", t), g[2]))
                if g[3] != "?" and fits(g[:3], w[:3]):
                    new.append((("U", b, u) if by else ("U", u), g[3]))
            for line, value in new:
                votes[line][value].add(r["character"])
                items[line, value].add(r["item"])
    least, out = {"page": 2, "block": 3, "tables": 3, "tables by block": 2}[kind], {}
    for line, d in votes.items():
        known = page_of(line) if kind == "page" else str(line) if kind == "block" else (TENS if line[0] == "T" else UNITS)[line[-1]]
        v = min(d, key=lambda z: (-len(d[z]), z))
        if v != known and len(d[v]) >= least and len(d[v]) > len(d.get(known, ())) and len(items[line, v]) >= 2:
            out[line] = v
    return out


def one_digit(X):
    """(row, position, digit of the rule, digit copied) for the misses with a single digit in conflict."""
    return [(r, *wrong(r["group"], rule(nearest(r)[1]))[0]) for r in X if not agrees(r) and nearest(r)[0] == 1]


def learn_confusions(X, directed):
    chars, items = defaultdict(set), defaultdict(set)
    for r, _, a, b in one_digit(X):
        q = (a, b) if directed else tuple(sorted((a, b)))
        chars[q].add(r["character"])
        items[q].add(r["item"])
    kept = {q for q in chars if len(chars[q]) >= 3 and len(items[q]) >= 2}
    return kept if directed else kept | {q[::-1] for q in kept}


def accepted(r, numbers, pairs):
    W = [wrong(r["group"], rule(n)) for n in numbers]
    return any(not w or (len(w) == 1 and w[0][1:] in pairs) for w in W)


def measure(E, pairs=()):
    k, rnd, numbers, best = sum(accepted(r, r["n"], pairs) for r in E), random.Random(2612), [r["n"] for r in E], 0
    for _ in range(200):
        rnd.shuffle(numbers)
        best = max(best, sum(accepted(r, n, pairs) for r, n in zip(E, numbers)))
    print(f"     {k / len(E):.3f}, best of 200 shuffles {best / len(E):.3f}")
    return k, len(E), k / len(E) >= .85 and k / len(E) >= best / len(E) + .30


print("\nThe twelve trials")
WANT = {("failed H", True): (10, 184), ("failed H", False): (11, 190), ("failed L", True): (2, 297), ("failed L", False): (3, 301)}
for a, b, known in (("failed H", "failed L", (172, 231)), ("failed L", "failed H", (288, 392))):
    check(f"{b}, frozen rule", measure(CASES[b]), (*known, False))
    check(f"{b}, if every one-digit miss were accepted", sum(nearest(r)[0] <= 1 for r in CASES[b]), 209 if b == "failed L" else 351)
    for kind in ("page", "block", "tables", "tables by block"):
        check(f"{a} -> {b}, {kind}, lines learned", learn_variant(kind, SET[a]), {})
    for directed in (True, False):
        S = learn_confusions(SET[a], directed)
        size, want = WANT[a, directed]
        what = f"{a} -> {b}, {'directed' if directed else 'undirected'} confusions"
        check(what + ", pairs learned", len(S) if directed else len(S) // 2, size)
        check(what, measure(CASES[b], S), (want, known[1], False))
        pool = [(str(p), str(q)) for p in range(10) for q in range(10) if (p != q if directed else p < q)]
        rnd, gains = random.Random(99), []
        for _ in range(500):
            s = set(rnd.sample(pool, size))
            gains.append(sum(accepted(r, r["n"], s if directed else s | {q[::-1] for q in s}) for r in CASES[b]) - known[0])
        print(f"     gain {want - known[0]}; 500 random lists of the same length: mean {sum(gains) / 500:.1f}, 95th percentile {sorted(gains)[474]}")

print("\nWhat the misses look like, all places with three digits or more")
ALL = sum(SET.values(), [])
places = lambda X: sum(r["k"] for r in X)
check("places, misses", (places(ALL), places([r for r in ALL if not agrees(r)])), (2050, 344))
U = one_digit(ALL)
check("one-digit misses", sum(r["k"] for r, *_ in U), 226)
D, D2 = Counter(), Counter()
for r, _, a, b in U:
    D[a + ">" + b] += r["k"]
    D2["".join(sorted(a + b))] += r["k"]
check("rule > copy", [D[q] for q in ("3>2", "2>3", "1>7", "7>1", "6>7", "3>4", "8>5", "4>1")], [26, 5, 14, 2, 12, 9, 8, 8])
check("either way", [D2[q] for q in ("23", "17", "67", "14", "34", "79", "89", "58")], [31, 16, 15, 14, 14, 13, 9, 8])
for s, want in (("何應欽", (18, 7)), ("李濟琛", (6, 6)), ("譚延闓", (2, 1))):
    check(f"3>2 and 1>7, {s}", tuple(sum(r["k"] for r, _, a, b in U if r["sender"] == s and (a, b) == q) for q in (("3", "2"), ("1", "7"))), want)
for name, X, want in (("passed", SET["passed"], [39, 38, 58, 56]), ("failed", SET["failed H"] + SET["failed L"] + [r for r in ALL if r["item"] == "00010-010"], [96, 89, 98, 72])):
    c = Counter()
    for r in X:
        for j, *_ in wrong(r["group"], rule(nearest(r)[1])):
            c[j] += r["k"]
    check(f"{name}, wrong digits by position", [c[j] for j in range(4)], want)
same = sum(r["k"] for r, j, a, b in U if len(r["reader1"]) == len(r["reader2"]) == 4 and r["reader1"][j] == r["reader2"][j] == b)
check("one-digit misses where both readers wrote the wrong digit", same, 194)
yi = [r for r in ALL if r["character"] == "已"]
check("已: rule, rule for 巳", (rule(1571), rule(1570)), ("1710", "1781"))
check("已 copied 1781 or 178?, items", sorted({r["item"] for r in yi if r["group"] in ("1781", "178?")}), ["00002-047", "00009-032", "00011-007", "00011-015"])
odd = [r for r in ALL if r["character"] in "淵耕" and r["item"] == "00011-006"]
check("淵 and 耕 on 00011-006: group, digits in conflict", sorted((r["character"], r["group"], nearest(r)[0]) for r in odd), [("淵", "6055", 4), ("淵", "7065", 4), ("淵", "706?", 3), ("耕", "7065", 4)])
sys.exit(bool(failed))
