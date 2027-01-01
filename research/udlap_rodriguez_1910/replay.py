#!/usr/bin/env python3
"""Recompute every count of README.md from pairs.tsv and key.tsv (no network). Exit 0 if all match."""
import collections, csv, os, random, sys

H = os.path.dirname(os.path.abspath(__file__))
def rows(n):
    with open(os.path.join(H, n), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))
P, KR = rows("pairs.tsv"), rows("key.tsv")
KEY = {r["number"]: r["value"] for r in KR if r["status"] != "conflict_excluded"}
STATUS = {r["number"]: r["status"] for r in KR}
# UDLAP record of folio 4515, without the last word, which is in clear on the sheet
WORDS = "vuelve acosta en comision ayudalo y apoyalo energica y".split()
CLEAR = "".join(WORDS)
BAD = []
def check(name, got, want):
    if got != want: BAD.append(name)
    print(("ok   " if got == want else "DIFF ") + name, got, "" if got == want else f"(README: {want})")

# 1. The table follows from the four learning sheets
occ = collections.defaultdict(list)
for r in P:
    if r["role"] == "learning" and "?" not in r["number"] and r["gloss"] not in ("?", "-"):
        occ[r["number"]].append(r["gloss"])
def rule(v):
    l, k = collections.Counter(v).most_common(1)[0]
    if k / len(v) < 2 / 3: return "-", "conflict_excluded"
    return l, "established" if k >= 2 else "weak"
check("table rebuilt from learning sheets", {n: rule(v) for n, v in occ.items()} == {r["number"]: (r["value"], r["status"]) for r in KR}, True)
check("table: established, weak, excluded", tuple(sum(r["status"] == s for r in KR) for s in ("established", "weak", "conflict_excluded")), (41, 16, 2))
check("numbers copied per sheet", {p: sum(r["piece"] == p for r in P) for p in ("4459", "4669", "4726", "4769", "4515", "4730")},
      {"4459": 53, "4669": 36, "4726": 94, "4769": 92, "4515": 46, "4730": 69})
check("agree column", all(r["agree"] == ("-" if r["gloss"] in "?-" or r["number"] not in KEY else str(int(KEY[r["number"]] == r["gloss"]))) for r in P), True)

# 2. The two measures
def shuffled(seed):
    rnd = random.Random(seed); ks = sorted(KEY); vs = [KEY[k] for k in ks]
    for _ in range(200):
        v = vs[:]; rnd.shuffle(v); yield dict(zip(ks, v))
def align(nums, table, clear):
    n, m = len(nums), len(clear)
    S = [[-(i + j) if not (i and j) else 0 for j in range(m + 1)] for i in range(n + 1)]
    e = lambda i, j: 1 if table.get(nums[i]) == clear[j] else 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i][j] = max(S[i-1][j-1] + e(i-1, j-1), S[i-1][j] - 1, S[i][j-1] - 1)
    i, j, out = n, m, [None] * n
    while i and j:
        if S[i][j] == S[i-1][j-1] + e(i-1, j-1): out[i-1] = j-1; i -= 1; j -= 1
        elif S[i][j] == S[i-1][j] - 1: i -= 1
        else: j -= 1
    return out
def count(nums, good, keep=lambda i: True):
    idx = [i for i, x in enumerate(nums) if x in KEY and keep(i)]
    return sum(good(i) for i in idx), len(idx)
def strict(nums, good):
    d = collections.defaultdict(list)
    for i, x in enumerate(nums):
        if x in KEY: d[x].append(good(i))
    return sum(sum(v) > len(v) / 2 for v in d.values()), len(d)
est = lambda nums: (lambda i: STATUS[nums[i]] == "established")

N15 = [r["number"] for r in P if r["piece"] == "4515"]
def good15(t):
    o = align(N15, t, CLEAR)
    return o, lambda i: o[i] is not None and t.get(N15[i]) == CLEAR[o[i]]
o15, g15 = good15(KEY)
check("4515 numbers and letters of the record", (len(N15), len(CLEAR)), (46, 46))
check("4515 alignment is one to one", o15 == list(range(46)), True)
check("4515 all", count(N15, g15), (41, 43))
check("4515 without the first 12", count(N15, g15, lambda i: i >= 12), (30, 32))
w = [good15(t)[1] for t in shuffled(19101118)]
best = lambda nums, gs, keep=lambda i: True: round(max(a / b for a, b in (count(nums, g, keep) for g in gs)), 4)
check("4515 best shuffled table", best(N15, w), 0.2791)
check("4515 best shuffled table, without the first 12", best(N15, w, lambda i: i >= 12), 0.3125)
check("4515 distinct numbers", strict(N15, g15), (28, 30))
check("4515 established values only", count(N15, g15, est(N15)), (40, 40))
def words(ok):
    p = n = 0
    for x in WORDS: n += all(ok(i) for i in range(p, p + len(x))); p += len(x)
    return n, len(WORDS)
check("4515 whole cipher words, table alone", words(lambda i: KEY.get(N15[i]) == CLEAR[i]), (4, 9))

P30 = [r for r in P if r["piece"] == "4730"]
G30 = [r["gloss"] for r in P30]
N30 = [r["number"] if r["gloss"] != "?" else "??" for r in P30]
g30 = lambda t: (lambda i: t[N30[i]] == G30[i])
check("4730 places, unread letters", (len(G30), G30.count("?")), (69, 1))
check("4730 all", count(N30, g30(KEY)), (59, 61))
check("4730 best shuffled table", best(N30, [g30(t) for t in shuffled(19101121)]), 0.2459)
check("4730 distinct numbers", strict(N30, g30(KEY)), (33, 34))
check("4730 established values only", count(N30, g30(KEY), est(N30)), (55, 57))

# 3. Exploratory, after the measures: a 3 x 10 table (three groups of tens, one letter per group and unit)
GROUPS = ("124", "369", "578")
row = lambda n: next((k for k, g in enumerate(GROUPS) if n[0] in g), None)
C = collections.defaultdict(collections.Counter)
for n, v in occ.items(): C[row(n), n[1]].update(v)
CELL = {k: c.most_common(1)[0][0] for k, c in C.items() if c.most_common(1)[0][1] / sum(c.values()) >= 2 / 3}
RELABEL = dict(CELL); RELABEL[2, "6"] = "y"; RELABEL[2, "0"] = "z"
get = lambda t: (lambda n: t.get((row(n), n[1]), "."))
f0, f1 = get(CELL), get(RELABEL)
g0 = [r for r in P30 if r["gloss"] != "?"]
check("explor. cells filled", len(CELL), 24)
check("explor. values that fit their cell", (sum(CELL.get((row(n), n[1])) == v for n, v in KEY.items()), len(KEY)), (54, 57))
check("explor. 4515, letters as copied", sum(f0(n) == c for n, c in zip(N15, CLEAR)), 42)
check("explor. 4515, y and z relabelled", sum(f1(n) == c for n, c in zip(N15, CLEAR)), 46)
check("explor. 4515, whole cipher words, relabelled", words(lambda i: f1(N15[i]) == CLEAR[i]), (9, 9))
check("explor. 4730, letters as copied", (sum(f0(r["number"]) == r["gloss"] for r in g0), len(g0)), (64, 68))
check("explor. 4730, y and z relabelled", (sum(f1(r["number"]) == r["gloss"] for r in g0), len(g0)), (65, 68))
def agreeing(t):
    d = collections.defaultdict(set); n = collections.Counter()
    for x, v in t.items(): d[row(x), x[1]].add(v); n[row(x), x[1]] += 1
    several = [k for k in n if n[k] >= 2]
    return sum(len(d[k]) == 1 for k in several), len(several)
real = agreeing(KEY); chance = max(agreeing(t)[0] for t in shuffled(1910))
print("cells with two or more numbers that all agree:", real, "best of 200 shuffled:", chance)
for k, g in enumerate(GROUPS): print("  tens", g, " ".join(u + "=" + RELABEL.get((k, u), "?") for u in "0123456789"))
check("explor. cells whose numbers all agree", real, (16, 17))
check("explor. the same, best shuffled table", chance, 1)
sys.exit(1 if BAD else 0)
