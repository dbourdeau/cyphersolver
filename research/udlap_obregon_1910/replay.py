#!/usr/bin/env python3
"""Recount every figure of README.md from pairs.tsv and key.tsv. No network. Exit 0 when nothing differs."""
import csv, math, os, random, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 19101118


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter="\t", quoting=csv.QUOTE_NONE))


PAIRS, KEYROWS = load("pairs.tsv"), load("key.tsv")
KEY = {r["number"]: r["letter"] for r in KEYROWS if r["letter"] != "-"}
EST = {r["number"]: r["letter"] for r in KEYROWS if r["status"] == "established"}
bad = []


def check(label, got, want):
    print(("ok   " if got == want else "DIFF ") + f"{label}: {got}" + ("" if got == want else f" (README: {want})"))
    if got != want:
        bad.append(label)


def align(tokens, clear, table):
    """Ordered alignment: equal +1, different -1, gap -1, unknown 0; free ends on the clear side."""
    letters = [v if k == "W" else table.get(v) for k, v in tokens]
    n, m = len(letters), len(clear)
    sc = lambda a, b: 0 if a in (None, "?") else (1 if a == b else -1)
    d = [[0] * (m + 1)]
    for i in range(1, n + 1):
        p, r = d[-1], [-i]
        for j in range(1, m + 1):
            r.append(max(p[j - 1] + sc(letters[i - 1], clear[j - 1]), p[j] - 1, r[j - 1] - 1))
        d.append(r)
    j, i, out = max(range(m + 1), key=lambda q: d[n][q]), n, [None] * n
    while i > 0:
        if j > 0 and d[i][j] == d[i - 1][j - 1] + sc(letters[i - 1], clear[j - 1]):
            out[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif d[i][j] == d[i - 1][j] - 1:
            i -= 1
        else:
            j -= 1
    return out


def piece(p):
    rows = [r for r in PAIRS if r["piece"] == p]
    clear, word = {}, {}
    for r in rows:
        if r["clear_index"] != "-":
            clear[int(r["clear_index"])], word[int(r["clear_index"])] = r["clear"], int(r["clear_word"])
    text = "".join(clear[i] for i in range(len(clear)))
    return [r for r in rows if r["kind"] != "C"], text, word


def score(rows, text, table, skip=0):
    al = align([(r["kind"], r["value"]) for r in rows], text, table)
    res, seen = [], 0
    for r, j in zip(rows, al):
        if r["kind"] != "N":
            continue
        seen += 1
        if r["value"] in table and r["uncertain"] == "0" and seen > skip:
            res.append((r["value"], j is not None and text[j] == table[r["value"]]))
    return res, al


# 1. the key follows from the training places
votes = defaultdict(list)
for r in PAIRS:
    if r["role"] == "training" and r["use"] != "none":
        votes[r["value"]].append(r["gloss"] if r["use"] == "gloss" else r["clear"])
rebuilt = {}
for n, v in votes.items():
    a, c = Counter(v).most_common(1)[0]
    rebuilt[n] = (a, "established" if c >= 2 else "weak") if c / len(v) >= 0.75 else ("-", "conflict")
check("key.tsv rebuilt from training places", rebuilt == {r["number"]: (r["letter"], r["status"]) for r in KEYROWS}, True)
check("key: letters / established / weak / conflict", [len(KEY)] + [Counter(r["status"] for r in KEYROWS)[s] for s in ("established", "weak", "conflict")], [43, 36, 7, 1])
tr = Counter((r["piece"], r["use"] != "none") for r in PAIRS if r["role"] == "training")
check("training places used/all 4561, 4722, 4490", [[tr[p, True], tr[p, True] + tr[p, False]] for p in ("4561", "4722", "4490")], [[20, 27], [33, 37], [112, 117]])

# 2. held-out telegrams
WANT = {
    "4977": dict(numbers=103, cases=[90, 90], best=0.3778, need=77, strict=[35, 35], est=[84, 84], words=[26, 15, 50], ext=22),
    "4520": dict(numbers=45, cases=[36, 36], best=0.3889, need=31, strict=[24, 24], est=[35, 35], words=[9, 5, 30], ext=5),
}
unseen = []
for p, w in WANT.items():
    rows, text, word = piece(p)
    res, al = score(rows, text, KEY)
    rnd, ks, wit = random.Random(SEED), sorted(KEY), []
    for _ in range(200):
        v = [KEY[k] for k in ks]
        rnd.shuffle(v)
        s, _a = score(rows, text, dict(zip(ks, v)))
        wit.append(sum(o for _n, o in s) / len(s))
    per = defaultdict(list)
    for n, o in res:
        per[n].append(o)
    check(p + " numbers", sum(r["kind"] == "N" for r in rows), w["numbers"])
    check(p + " cases right/all", [sum(o for _n, o in res), len(res)], w["cases"])
    check(p + " best of 200 shuffled keys", round(max(wit), 4), w["best"])
    check(p + " minimum needed", math.ceil(0.85 * len(res) - 1e-9), w["need"])
    check(p + " strict, by distinct numbers", [sum(all(v) for v in per.values()), len(per)], w["strict"])
    e, _a = score(rows, text, EST)
    check(p + " established values only", [sum(o for _n, o in e), len(e)], w["est"])
    if p == "4977":
        e, _a = score(rows, text, KEY, 10)
        check(p + " without the 10 places known beforehand", [sum(o for _n, o in e), len(e)], [80, 80])
    # words: enciphered words; words whose every letter comes from the frozen key (or the sheet's own clear)
    ok, enc = {}, set()
    for r, j in zip(rows, al):
        if j is None:
            continue
        if r["kind"] == "N":
            enc.add(word[j])
            ok[j] = KEY.get(r["value"]) == text[j]
        else:
            ok[j] = r["value"] == text[j]
    strict = sum(all(ok.get(j, False) for j in word if word[j] == q) for q in enc)
    check(p + " words: enciphered, strict, all in text", [len(enc), strict, len(set(word.values()))], w["words"])
    for r, j in zip(rows, al):
        if r["kind"] == "N" and r["value"] not in KEY:
            unseen.append((p, r["value"], text[j] if j is not None else "-"))

# 3. exploratory
rowof = {t: i for i, g in enumerate(("134", "259", "678")) for t in g}
same = Counter()
for a in KEY:
    for b in KEY:
        if a < b and a[1] == b[1]:
            same[rowof[a[0]] == rowof[b[0]], KEY[a] == KEY[b]] += 1
check("row rule, same row: equal, different", [same[True, True], same[True, False]], [32, 0])
check("row rule, other row: equal, different", [same[False, True], same[False, False]], [0, 65])
cell = {(rowof[n[0]], n[1]): l for n, l in KEY.items()}
pred = [(p, n, cell.get((rowof[n[0]], n[1])), c) for p, n, c in unseen]
hit = [x for x in pred if x[2]]
check("row rule on numbers outside the key: right, predicted, places", [sum(x[2] == x[3] for x in hit), len(hit), len(pred)], [11, 12, 20])
print("     misses:", [x for x in hit if x[2] != x[3]], "| no prediction:", [(x[0], x[1], x[3]) for x in pred if not x[2]])
for p, w in WANT.items():
    rows, text, word = piece(p)
    al = align([(r["kind"], r["value"]) for r in rows], text, KEY)
    ok, enc = {}, set()
    for r, j in zip(rows, al):
        if j is not None:
            v = r["value"]
            if r["kind"] == "N":
                enc.add(word[j])
                v = KEY.get(v) or cell.get((rowof[v[0]], v[1]))
            ok[j] = v == text[j]
    check(p + " enciphered words with the row rule added", sum(all(ok.get(j, False) for j in word if word[j] == q) for q in enc), w["ext"])
x = [r for r in PAIRS if r["piece"] == "4040"]
t = [r for r in x if r["value"] in KEY]
check("4040 glosses agreeing with the key, comparable, all", [sum(KEY[r["value"]] == r["gloss"] for r in t), len(t), len(x)], [21, 21, 24])
back = defaultdict(list)
for p in WANT:
    for r in PAIRS:
        if r["piece"] == p and r["kind"] == "N" and r["clear"] != "-":
            back[r["value"]].append(r["clear"])
back = {n: Counter(v).most_common(1)[0][0] for n, v in back.items()}
g = [r for r in PAIRS if r["piece"] in ("4561", "4722") and r["gloss"] not in "-?" and r["value"] in back]
check("reverse test (letters from 4977+4520 on the glosses): right, all", [sum(back[r["value"]] == r["gloss"] for r in g), len(g)], [46, 51])
print("     misses:", [(r["piece"], r["line"], r["rank"], r["value"], r["gloss"], back[r["value"]]) for r in g if back[r["value"]] != r["gloss"]])

print("RESULT:", "no difference" if not bad else f"{len(bad)} difference(s): {bad}")
sys.exit(1 if bad else 0)
