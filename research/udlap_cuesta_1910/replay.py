"""Recount every figure of README.md from the files of this folder. No network.
Exit code 0 if nothing differs. Usage: python3 -I -B replay.py"""
import collections
import csv
import math
import os
import random
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
TRAIN = ["4210", "4249", "4293", "4344", "4348", "4718"]
HELD = ["4327", "4338", "4427"]
bad = []


def check(name, got, want):
    print(("ok   " if got == want else "DIFF ") + f"{name}: {got}" + ("" if got == want else f" (README: {want})"))
    if got != want:
        bad.append(name)


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if "a" <= c <= "z")


def align(nums, key, plain):
    """match +1, mismatch -1, number without a value 0, gap -1; free gaps at both ends of the plain only."""
    n, m, low = len(nums), len(plain), -10**9
    s = [[low] * (m + 1) for _ in range(n + 1)]
    t = [[None] * (m + 1) for _ in range(n + 1)]
    s[0] = [0] * (m + 1)
    for i in range(1, n + 1):
        v = key.get(nums[i - 1])
        w = len(v) if v else 1
        for j in range(m + 1):
            if j >= w and s[i - 1][j - w] > low:
                x = s[i - 1][j - w] + (0 if v is None else 1 if plain[j - w:j] == v else -1)
                if x > s[i][j]:
                    s[i][j], t[i][j] = x, "d"
            if s[i - 1][j] - 1 > s[i][j]:
                s[i][j], t[i][j] = s[i - 1][j] - 1, "u"
            if j and s[i][j - 1] - 1 > s[i][j]:
                s[i][j], t[i][j] = s[i][j - 1] - 1, "l"
    j = max(range(m + 1), key=lambda x: s[n][x])
    i, res = n, [None] * n
    while i:
        v = key.get(nums[i - 1])
        w = len(v) if v else 1
        if t[i][j] == "d":
            res[i - 1] = None if v is None else plain[j - w:j] == v
            i, j = i - 1, j - w
        elif t[i][j] == "u":
            res[i - 1] = None if v is None else False
            i -= 1
        else:
            j -= 1
    return res


def share(res):
    e = [r for r in res if r is not None]
    return sum(e), len(e)


def usable(r):
    return r["uncertain"] == "0" and re.fullmatch(r"\d\d", r["number"]) and norm(r["gloss_letter"])


def learn(rows):
    c = collections.defaultdict(collections.Counter)
    for r in rows:
        if usable(r):
            c[r["number"]][norm(r["gloss_letter"])] += 1
    out = {}
    for n, x in c.items():
        top = x.most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            out[n] = (top[0][0], top[0][1], sum(x.values()))
    return out


pairs = table("pairs.tsv")
keyrows = table("key.tsv")
key = {r["number"]: r["value"] for r in keyrows}

# table
again = learn([r for r in pairs if r["role"] == "training"])
check("key.tsv rebuilt from the training sheets", again == {r["number"]: (r["value"], int(r["places_for"]), int(r["places_total"])) for r in keyrows}, True)
check("numbers, established, weak", (len(key), sum(r["status"] == "established" for r in keyrows), sum(r["status"] == "weak" for r in keyrows)), (53, 44, 9))
check("weak numbers", " ".join(r["number"] for r in keyrows if r["status"] == "weak"), "27 41 58 73 75 77 85 87 95")
tr = [r for r in pairs if r["role"] == "training"]
check("training places, used", (len(tr), sum(bool(usable(r)) for r in tr)), (406, 316))
check("conflicting places among those used", sum(r["number"] in key and key[r["number"]] != norm(r["gloss_letter"]) for r in tr if usable(r)), 1)
check("places per training sheet", [sum(r["folio"] == f for r in tr) for f in TRAIN], [71, 56, 95, 99, 67, 18])

# agreement column
for r in pairs:
    ref = r["record_letter"] if r["role"] == "held_out" else r["gloss_letter"]
    v = key.get(r["number"], "-")
    a = "-" if v == "-" or ref in ("-", "?") else str(int(v == ref))
    if (v, a) != (r["table_value"], r["agreement"]):
        bad.append("pairs row")
        print("DIFF pairs row", r)

# the three measurements
want = {
    "4327": (94, 83, 83, 0.3855, 71, 12, (37, 37), (83, 83)),
    "4338": (78, 75, 76, 0.4079, 65, 10, (35, 35), (73, 74)),
    "4427": (21, 20, 20, 0.4500, 17, 3, (18, 18), (20, 20)),
}
status = {r["number"]: r["status"] for r in keyrows}
clear = {r["folio"]: norm(r["record_text"]) for r in table("clear.tsv")}
for f in HELD:
    nums = [r["number"] for r in pairs if r["folio"] == f]
    res = align(nums, key, clear[f])
    ok, n = share(res)
    rng = random.Random(19101110)
    ks = sorted(key)
    vs = [key[k] for k in ks]
    best = 0
    for _ in range(200):
        p = vs[:]
        rng.shuffle(p)
        a, b = share(align(nums, dict(zip(ks, p)), clear[f]))
        best = max(best, a / b)
    need = max(math.ceil(0.85 * n - 1e-9), math.ceil((best + 0.30) * n - 1e-9))
    d = collections.defaultdict(list)
    for x, r in zip(nums, res):
        if r is not None:
            d[x].append(r)
    est = [r for x, r in zip(nums, res) if r is not None and status[x] == "established"]
    got = (len(nums), ok, n, round(best, 4), need, ok - need, (sum(2 * sum(v) > len(v) for v in d.values()), len(d)), (sum(est), len(est)))
    check(f"{f} numbers, right, evaluable, best control, needed, margin, distinct, established", got, want[f])

# words
w = table("words.tsv")
for r in w:
    nums = [x["number"] for x in pairs if x["folio"] == r["folio"]][int(r["first_place"]) - 1:int(r["last_place"])]
    out = "".join(key.get(x, "_") for x in nums)
    if (out, str(int(out == r["word"].strip("-")))) != (r["table_output"], r["by_table_alone"]):
        bad.append("words row")
        print("DIFF words row", r)
check("cipher words by the table alone", [(sum(r["by_table_alone"] == "1" for r in w if r["folio"] == f), sum(r["folio"] == f for r in w)) for f in HELD], [(10, 18), (14, 17), (3, 4)])
check("cipher words, three sheets", (sum(r["by_table_alone"] == "1" for r in w), len(w)), (27, 39))


# exploratory
def cell(n):
    return "ABC"[(int(n[0]) - 1) // 3] + n[1]


def half(a, b):
    k = learn([r for r in tr if r["folio"] in a])
    t = [r for r in tr if r["folio"] in b and usable(r) and r["number"] in k]
    return sum(k[r["number"]][0] == norm(r["gloss_letter"]) for r in t), len(t)


h1, h2 = ["4210", "4249", "4293"], ["4344", "4348", "4718"]
check("exploratory, halves", (half(h1, h2), half(h2, h1)), ((136, 136), (164, 165)))
cells = collections.defaultdict(set)
for n, v in key.items():
    cells[cell(n)].add(v)
check("exploratory, cells filled, cells with one letter", (len(cells), sum(len(v) == 1 for v in cells.values())), (21, 20))
check("exploratory, the odd cell", [(c, sorted(v)) for c, v in cells.items() if len(v) > 1], [("C3", ["a", "g"])])
ext = table("extension_exploratory.tsv")
seen = collections.defaultdict(set)
for r in pairs:
    if r["role"] == "held_out" and r["number"] not in key:
        seen[r["number"]].add(r["record_letter"])
check("extension values come from the record letters", {n: sorted(v) for n, v in seen.items()}, {r["number"]: [r["value"]] for r in ext})
pred = [r for r in ext if cell(r["number"]) in cells]
check("exploratory, numbers with a frozen column: right, all, places", (sum(cells[cell(r["number"])] == {r["value"]} for r in pred), len(pred), sum(len(r["places"].split()) for r in pred)), (6, 6, 8))
check("exploratory, numbers known from the record only", [r["number"] for r in ext if cell(r["number"]) not in cells], ["33", "45", "46", "55", "65"])

# comparison with published tables, only where the full repository is present
near = {"ahumada1910": (2, 48), "bravo1910": (6, 49), "gordillo1911": (6, 49), "gomez1910": (2, 42), "berriozabal1896": (3, 20)}
for name, exp in near.items():
    path = os.path.join(HERE, "..", "..", "targets", name, "key.tsv")
    if not os.path.exists(path):
        print(f"skip exploratory, {name}: table not in this checkout")
        continue
    k = {}
    for line in open(path, encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) > 1 and re.fullmatch(r"\d\d", p[0]):
            k[p[0]] = p[1].lower()
    both = [n for n in key if n in k]
    check(f"exploratory, same value as {name}", (sum(k[n] == key[n] for n in both), len(both)), exp)

print("no difference" if not bad else f"{len(bad)} difference(s)")
sys.exit(1 if bad else 0)
