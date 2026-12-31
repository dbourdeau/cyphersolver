"""Recounts the figures of README.md from pairs.tsv and pairs-second.tsv and checks key.tsv. Exit code 1 if one differs.

    python replay.py

A place is evaluable when its character and at least three digits are settled. It agrees when every visible digit is
the one the rule gives. A character counts once, at its first evaluable place (column first).
Every other published rule is tried too if research/taiwan_00007_serie1/rules.py is present.
"""
import csv, random, runpy, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def cut(n):
    """Public number less one, as page, tens, units."""
    return (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10


# --- rules written before these telegrams were opened
def dong(n):      # 東密
    p, t, u = cut(n)
    if n < 1 or p > 78:
        return None
    a = (41, 40, 21, 60, 61, 80, 81, 99)[p // 10]
    return f"{a + p % 10 if p // 10 % 2 == 0 else a - p % 10:02d}{'0975324681'[t]}{'6853914027'[u]}"


def zhan(n):      # 戰密
    p, t, u = cut(n)
    if n < 1 or p > 89:
        return None
    return (f"{p // 9}{p % 9 + 1}" if p >= 9 else f"0{9 - p}") + "0759368142"[t] + "0975324681"[u]


def shi(n):       # the rule written for item 002-090101-00002-003 (王俊)
    p, t, u = cut(n)
    return None if n < 1 or p > 98 else f"{99 - p if p < 20 else p - 19:02d}{'0759368142'[t]}{'1357924680'[u]}"


# --- rules written AFTER the measure, on these same sheets: exploratory
def jie(n):       # 介密, item 093
    p, t, u = cut(n)
    return f"{60 - p if p < 10 else p + 51 if p < 49 else p - 39:02d}{'3827451069'[t]}{'8073261495'[u]}" if 0 < n <= 9000 else None


def di(n):        # 滌密, item 107
    p, t, u = cut(n)
    return f"{p + 11 if p < 66 else 10 if p == 66 else 166 - p:02d}{'0975324681'[t]}{'3519287460'[u]}" if 0 < n <= 9000 else None


def xi(n):        # 禧密 (name probable), item 054; pages 5 to 13 are guesses
    p, t, u = cut(n)
    return f"{p + 76 if p < 11 else p + 25 if p < 51 else 86 - p:02d}{'9358614027'[t]}{'8635190472'[u]}" if 0 < n <= 8600 else None


public = lambda n: f"{n:04d}"
RULES = {"public code": public, "東密": dong, "戰密": zhan, "師密": shi, "介密": jie, "滌密": di, "禧密": xi}
KNOWN = ("public code", "東密", "戰密", "師密")


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


NUM, BODY, OUTSIDE = {}, defaultdict(list), defaultdict(list)
with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    for r in csv.DictReader(h, delimiter="\t"):
        NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
        for _ in range(int(r["places"])):
            if r["part"] == "body" and r["first"] != "-":
                BODY[r["item"]].append(r)
            elif r["group"].count("?") < 2:
                OUTSIDE[r["item"], r["part"]].append(r)
fits = lambda g, w: all(a in ("?", b) for a, b in zip(g, w))


def score(rule, places, num=NUM):
    k = n = 0
    for r in places:
        out = [g for g in map(rule, num[r["character"]]) if g]
        n += bool(out)
        k += any(fits(r["group"], g) for g in out)
    return k, n


def firsts(places):
    """One place for each character."""
    seen, out = set(), []
    for r in places:
        if r["first"] == "yes" and r["character"] not in seen:
            seen.add(r["character"])
            out.append(r)
    return out


def shuffled(places):
    """200 exchanges of the public numbers among the characters."""
    rnd, characters = random.Random(20201000), sorted({r["character"] for r in places})
    for _ in range(200):
        q = characters[:]
        rnd.shuffle(q)
        yield {a: NUM[b] for a, b in zip(characters, q)}


def verdict(s, scores):
    best, r = max(k / max(n, 12) for k, n in scores), s[0] / s[1] if s[1] else 0
    return s, round(best, 3), "no verdict" if s[1] < 12 else "passed" if r >= 0.85 and r >= best + 0.30 else "failed"


def fixed(rule, item):
    body = BODY[item]
    return verdict(score(rule, firsts(body)), (score(rule, firsts(body), num) for num in shuffled(body)))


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


def learned(train, test, everything):
    """The form is chosen on the learning part, one character left out at a time."""
    chars = sorted({r["character"] for r in train})
    left = {f: sum(score(learn(f, [r for r in train if r["character"] != c]), [r for r in train if r["character"] == c])[0] for c in chars) for f in FORMS}
    form = max(FORMS, key=lambda f: left[f])
    return verdict(score(learn(form, train), test), (score(learn(form, train, num), test, num) for num in shuffled(everything)))


print("--- rules written beforehand, untouched")
WANT = {"066": ("東密", (73, 100), 0.05, "failed"), "067": ("東密", (72, 83), 0.06, "passed"), "103": ("東密", (50, 64), 0.047, "failed"),
        "104": ("東密", (35, 43), 0.07, "failed"), "095": ("戰密", (45, 55), 0.073, "failed"), "105": ("戰密", (62, 74), 0.054, "failed"),
        "098": ("師密", (16, 22), 0.182, "failed"), "054": None, "093": None, "107": None}
for item, want in WANT.items():
    if want:
        check(f"{item}, {want[0]}", fixed(RULES[want[0]], item), want[1:])
    others = [score(RULES[k], firsts(BODY[item]))[0] for k in KNOWN if not want or k != want[0]]
    check(f"{item}, most characters under another of these four", max(others) <= 1, True)
serie = HERE.parent / "taiwan_00007_serie1" / "rules.py"
if serie.exists():
    twenty = runpy.run_path(str(serie))["RULES"]
    same = {"東密": "007", "戰密": "戰密"}
    for item, want in WANT.items():
        top = max(score(f, firsts(BODY[item]))[0] for k, f in twenty.items() if not want or k != same.get(want[0]))
        check(f"{item}, at most two characters under any other of the twenty rules", top <= 2, True)
else:
    print("skip the other rules: research/taiwan_00007_serie1/rules.py is not here")

print("--- exploratory, planned: a rule learned on the earlier half, new characters of the later half")
HALF = {"066": ((13, 24), 0.042, "failed"), "054": ((2, 6), 0.083, "no verdict"), "067": None, "093": ((28, 42), 0.027, "failed"),
        "095": ((3, 7), 0.083, "no verdict"), "098": ((0, 0), 0.0, "no verdict"), "103": ((11, 15), 0.083, "failed"),
        "104": ((3, 3), 0.083, "no verdict"), "105": ((12, 17), 0.053, "failed"), "107": ((7, 10), 0.071, "no verdict")}


def halves(item):
    one = [r for r in BODY[item] if r["half"] == "1"]
    known, two, seen = {r["character"] for r in one}, [], set()
    for r in BODY[item]:
        if r["half"] == "2" and r["first"] == "yes" and r["character"] not in known:
            two.append(r)
    return learned(one, two, BODY[item])


for item, want in HALF.items():
    if want:
        check(item, halves(item), want)

print("--- exploratory, planned: a rule learned on earlier telegrams of the same sender")
for a, b, want, new in ((("054", "093", "095"), ("104", "105"), ((0, 107), 0.019, "failed"), ((0, 66), 0.016, "failed")),
                        (("066",), ("103",), ((34, 49), 0.064, "failed"), ((25, 35), 0.032, "failed")),
                        (("067",), ("107",), ((0, 56), 0.021, "failed"), ((0, 43), 0.029, "failed"))):
    train = [r for i in a for r in BODY[i]]
    test = [r for i in b for r in BODY[i]]
    known = {r["character"] for r in train}
    check(f"{'+'.join(a)} to {'+'.join(b)}, all characters", learned(train, firsts(test), train + test), want)
    check(f"{'+'.join(a)} to {'+'.join(b)}, new characters", learned(train, [r for r in firsts(test) if r["character"] not in known], train + test), new)

print("--- exploratory, written afterwards on the same sheets: they prove nothing by themselves")
for item, name, want in (("093", "介密", (112, 137)), ("107", "滌密", (61, 69)), ("054", "禧密", (34, 47))):
    s, best, _ = fixed(RULES[name], item)
    check(f"{item}, {name}", s, want)
    codes = [RULES[name](n) for n in range(1, 8601)]
    check(f"{name}: 8600 numbers give 8600 different groups", len(set(codes)), 8600)

print("--- public code outside the body, groups with three digits or more")
check("addresses", [score(public, OUTSIDE[i, "address"]) for i in ("054", "067", "093", "095", "098", "103", "104", "107")],
      [(10, 10), (5, 7), (7, 7), (4, 5), (3, 6), (8, 11), (9, 10), (6, 8)])
check("signatures", [score(public, OUTSIDE[i, "signature"]) for i in ("066", "054", "067", "095", "098", "103", "104", "105", "107")],
      [(5, 5), (3, 5), (3, 5), (1, 1), (3, 5), (4, 12), (2, 3), (6, 6), (4, 4)])

with open(HERE / "key.tsv", encoding="utf-8") as h:
    key = list(csv.DictReader(h, delimiter="\t"))
bad = [r for r in key if (r["agree"] == "yes") != any(RULES[r["code"]](int(n)) == r["group"] for n in r["public_numbers"].split())]
check("key.tsv: rows where the column agree is wrong", len(bad), 0)
check("key.tsv: status", dict(Counter(r["status"] for r in key)), {"exploratory": 440, "measured": 41, "measured, differs": 9})
print("--- second round: new copies of 067 and 105, first count of 106 and 108")
SECOND = defaultdict(list)
with open(HERE / "pairs-second.tsv", encoding="utf-8") as h:
    for r in csv.DictReader(h, delimiter="\t"):
        NUM[r["character"]] = [int(x) for x in r["public_numbers"].split()]
        if r["part"] == "body" and r["first"] != "-":
            SECOND[r["item"]] += [r] * int(r["places"])
BODY.clear()
BODY.update(SECOND)
for item, name, want in (("067", "東密", ((72, 81), 0.049, "passed")), ("105", "戰密", ((62, 74), 0.054, "failed")), ("105", "東密", ((0, 74), 0.014, "failed")),
                         ("106", "師密", ((44, 56), 0.071, "failed")), ("108", "public code", ((62, 65), 0.062, "passed"))):
    check(f"{item}, {name}", fixed(RULES[name], item), want)
for item, name in (("106", "師密"), ("108", "public code")):
    others = {k: f for k, f in RULES.items() if k != name}
    if serie.exists():
        others.update({"rule " + k: f for k, f in twenty.items() if k != name})
    check(f"{item}, most characters under another rule tried here", max(score(f, firsts(BODY[item]))[0] for f in others.values()) <= 1, True)
sys.exit(bool(failed))
