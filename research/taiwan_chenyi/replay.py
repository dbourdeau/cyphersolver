"""Recounts the figures of README.md from pairs.tsv and pairs_second_copy.tsv, and checks key.tsv. Exit code 1 if one differs.

    python replay.py

A place is evaluable when its character and at least three digits are settled and the table says something about it.
It agrees when every visible digit is the one foretold. A character counts once, at its first evaluable place.
The twenty published rules are tried only if research/taiwan_00007_serie1/rules.py is present.
"""
import csv, random, runpy
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0

# Page table of item 002-090101-00007-005 (#5700), frozen before the images of these four items were opened.
# Public hundreds -> written hundreds; the last two digits do not change.
PAGES_005 = dict(x.split(":") for x in """00:92 01:91 03:89 04:88 05:86 06:85 07:84 08:83 09:82 10:81 11:80 13:72 14:73
16:74 17:76 18:77 19:78 20:79 21:69 23:67 24:66 25:65 26:64 28:62 29:61 30:60 31:59 32:58 33:56 36:55 37:53 39:50 41:01
42:02 43:03 45:05 47:07 51:11 52:12 56:16 58:19 59:20 60:21 61:22 63:24 65:26 66:27 71:32 72:33 73:34 74:35 78:39""".split())


def table_005(n):
    page = PAGES_005.get(f"{n // 100:02d}")
    return page and page + f"{n % 100:02d}"


def page_092(p):
    """Written after the measure, from the whole of item 00002-092: exploratory."""
    if p <= 16 and p % 2 == 0:
        return 90 - 5 * p
    for first, last, start, step in ((1, 17, 81, 2), (18, 34, 71, 2), (19, 35, 91, 2), (36, 52, 11, 2), (37, 53, 31, 2),
                                     (54, 70, 21, 2), (55, 71, 41, 2), (72, 80, 51, 1)):
        if first <= p <= last and (p - first) % step == 0:
            return start + (p - first) // step


def formula_092(n):
    m = n - 1
    page = page_092(m // 100) if n > 0 else None
    return None if page is None else f"{page:02d}" + "6473829150"[m // 10 % 10] + "0519283746"[m % 10]


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


NUM = {}


def read(name):
    body = defaultdict(list)
    with open(HERE / name, encoding="utf-8") as h:
        for r in csv.DictReader(h, delimiter="\t"):
            NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
            if r["part"] == "body":
                body[r["item"]].append(r)
    return body


BODY = read("pairs.tsv")
HEMI = ("00005-045", "00005-041", "00005-042")
XIN = "00002-092"


def fits(group, wanted):
    return all(a in ("?", b) for a, b in zip(group, wanted))


def score(rule, places, num=NUM):
    k = n = 0
    for r in places:
        out = [g for g in map(rule, num[r["character"]]) if g]
        n += bool(out)
        k += any(fits(r["group"], g) for g in out)
    return k, n


def shuffled(places):
    """200 exchanges of the public numbers among the characters."""
    rnd, characters = random.Random(700007), sorted({r["character"] for r in places})
    for _ in range(200):
        q = characters[:]
        rnd.shuffle(q)
        yield {a: NUM[b] for a, b in zip(characters, q)}


def verdict(s, scores):
    best = max(k / max(n, 12) for k, n in scores)
    r = s[0] / s[1] if s[1] else 0
    return s, round(best, 3), "no verdict" if s[1] < 12 else "passed" if r >= 0.85 and r >= best + 0.30 else "failed"


def fixed(rule, places, body):
    return verdict(score(rule, places), (score(rule, places, num) for num in shuffled(body)))


FORMS = [("same", 0, 0), ("same", 1, 0)] + [(o, e, p) for o in ("tens-units", "units-tens") for e in (0, 1) for p in (0, 1)]


def learn(form, places, num=NUM):
    """form: order, number minus one, tables by parity of the page"""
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
        x = m // 100 % 2 if parity else 0
        t, u = (g[2], g[3]) if order == "tens-units" else (g[3], g[2])
        if "?" not in g[:2]:
            v["p", m // 100][g[:2]] += 1
        if t != "?":
            v["t", x, m // 10 % 10][t] += 1
        if u != "?":
            v["u", x, m % 10][u] += 1
    key = {k: min(c, key=lambda z: (-c[z], z)) for k, c in v.items()}

    def rule(n):
        m = n - less
        if m < 0:
            return None
        p, x = m // 100, m // 100 % 2 if parity else 0
        if order == "same":
            return key["p", p] + f"{m % 100:02d}" if ("p", p) in key else None
        k = ("p", p), ("t", x, m // 10 % 10), ("u", x, m % 10)
        if any(z not in key for z in k):
            return None
        a, t, u = (key[z] for z in k)
        return a + (t + u if order == "tens-units" else u + t)
    return rule


def halves(item):
    body = BODY[item]
    train = [r for r in body if r["half"] == "1"]
    test = [r for r in body if r["half"] == "2" and r["first_in_item"] == "yes"]
    left_out = {f: sum(score(learn(f, [r for r in train if r["character"] != c]), [r for r in train if r["character"] == c])[0]
                       for c in {r["character"] for r in train}) for f in FORMS}
    form = max(FORMS, key=lambda f: left_out[f])
    return form, *verdict(score(learn(form, train), test), (score(learn(form, train, num), test, num) for num in shuffled(body)))


pool = [r for i in HEMI for r in BODY[i]]
every = pool + BODY[XIN]
once = lambda places, column: [r for r in places if r[column] == "yes"]
check("table of 005, the three items headed 和密", fixed(table_005, once(pool, "first_in_pool"), pool), ((47, 55), 0.073, "passed"))
check("table of 005, all four items", fixed(table_005, once(every, "first_in_pool"), every), ((47, 127), 0.024, "failed"))
for i, want in (("00005-045", ((20, 23), 0.174, "passed")), ("00005-041", ((19, 25), 0.2, "failed")),
                ("00005-042", ((14, 14), 0.357, "passed")), (XIN, ((0, 85), 0.012, "failed"))):
    check(f"table of 005 on {i}", fixed(table_005, once(BODY[i], "first_in_item"), BODY[i]), want)
check("00002-092, table learned on the earlier half", halves(XIN), (("tens-units", 1, 0), (24, 27), 0.048, "passed"))
check("00005-041, table learned on the earlier half", halves("00005-041"), (("same", 0, 0), (3, 3), 0.083, "no verdict"))
check("00002-092, formula written afterwards", score(formula_092, once(BODY[XIN], "first_in_item")), (94, 104))
pages = [page_092(p) for p in range(81)]
check("00002-092, formula: two pages never share a written page", len(set(pages)), 81)

# the second copy of the three items headed 和密; 00002-092 keeps its first copy
SECOND = read("pairs_second_copy.tsv")
pool2 = [r for i in HEMI for r in SECOND[i]]
seen = {r["character"] for r in pool2}
check("second copy: the three items headed 和密", fixed(table_005, once(pool2, "first_in_pool"), pool2), ((52, 61), 0.066, "passed"))
rest = [r for r in once(BODY[XIN], "first_in_item") if r["character"] not in seen]
check("second copy: all four items", fixed(table_005, once(pool2, "first_in_pool") + rest, pool2 + BODY[XIN]), ((52, 131), 0.031, "failed"))
for i, want in (("00005-045", ((20, 22), 0.227, "passed")), ("00005-041", ((22, 27), 0.148, "failed")), ("00005-042", ((17, 19), 0.211, "passed"))):
    check(f"second copy: table of 005 on {i}", fixed(table_005, once(SECOND[i], "first_in_item"), SECOND[i]), want)
check("usable places, first and second copy", [(len(BODY[i]), len(SECOND[i])) for i in HEMI], [(32, 30), (36, 39), (18, 21)])

other = HERE.parent / "taiwan_00007_serie1" / "rules.py"
if other.exists():
    rules = runpy.run_path(str(other))["RULES"]
    for i in ("00005-041", XIN):
        top = max(score(f, once(BODY[i], "first_in_item"))[0] for name, f in rules.items() if name != "005")
        check(f"{i}: most characters explained by any other published rule", top, {"00005-041": 0, XIN: 1}[i])
else:
    print("skip the twenty published rules: research/taiwan_00007_serie1/rules.py is not here")

with open(HERE / "key.tsv", encoding="utf-8") as h:
    key = list(csv.DictReader(h, delimiter="\t"))
count = Counter((r["code"], r["kind"], r["status"]) for r in key)
check("key.tsv: 和密 characters measured, agreeing and not", (count["hemi", "character", "measured"], count["hemi", "character", "measured, differs"]), (47, 8))
check("key.tsv: 新和密 characters measured, agreeing and not", (count["xinhemi", "character", "measured"], count["xinhemi", "character", "measured, differs"]), (24, 3))
bad = [r for r in key if r["kind"] == "page" and r["code"] == "hemi" and r["public"] in PAGES_005 and PAGES_005[r["public"]] != r["foretold"]]
bad += [r for r in key if r["kind"] == "page" and r["code"] == "xinhemi" and f"{page_092(int(r['public'])):02d}" != r["foretold"]]
check("key.tsv: page rows that differ from the tables above", len(bad), 0)
sys.exit(bool(failed))
