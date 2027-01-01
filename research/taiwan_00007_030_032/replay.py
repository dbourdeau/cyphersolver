"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

Not recounted: the eight older rules, the agreement of the readers, and the comparison with the pairs of other items.
"""
import collections, csv, itertools, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def cut(n):
    """Public number less one, as page, tens, units."""
    return (n - 1) // 100, (n - 1) // 10 % 10, (n - 1) % 10


# Rules of other telegrams of the volume, as written there.
def r019(n):
    p, t, u = cut(n)
    pages = [q for q in range(98, -1, -1) if q % 10 != 4]
    return f"{pages[p]:02d}{'0564738291'[t]}{'0564738291'[u]}" if p < len(pages) else None


def r023(n):
    p = n // 100
    q = p + 70 if p < 30 else 69 - p if p < 70 else 113 - p if p < 74 else None
    return None if q is None else f"{q:02d}{n % 100:02d}"


def r027(n):
    p, t, u = cut(n)
    q = 10 * p + 19 if p <= 8 else 10 * (p - 8) if p <= 17 else 10 * ((p - 18) // 8 + 1) + 8 - (p - 18) % 8
    return f"{q:02d}{('1920685347', '8751243069')[p % 2][t]}{('3692580147', '1372584609')[p % 2][u]}"


def r031(n):
    p, t, u = cut(n)
    return f"{(96 - p) % 100:02d}{('8642013579', '9753102468')[p % 2][t]}{'8642013579'[u]}"


def r039(n):
    p, t, u = cut(n)
    for a, b, q in ((0, 9, 31), (10, 18, 91), (19, 28, 51), (29, 38, 41), (39, 48, 21), (49, 57, 12), (58, 67, 81), (68, 77, 1)):
        if a <= p <= b:
            return f"{q + p - a:02d}{'4706253198'[t]}{'0975324681'[u]}"


def zhong(n):
    """The rule written AFTER the measure for -032."""
    p, t, u = cut(n)
    a, b = divmod(p + 26, 10)
    return f"{a}{b}{(u + b) % 10}{(t + a) % 10 if p % 2 else (a - 1 - t) % 10}" if p < 74 else None


fits = lambda g, v: v is not None and all(x in ("?", y) for x, y in zip(g, v))
with open(HERE / "pairs.tsv", encoding="utf-8") as h:
    rows = list(csv.DictReader(h, delimiter="\t"))
for r in rows:
    r["n"] = [] if r["public_numbers"] == "-" else [int(x) for x in r["public_numbers"].split()]
pick = lambda item, **k: [r for r in rows if r["item"] == item and all(r[a] == b for a, b in k.items()) for _ in range(int(r["places"]))]
score = lambda f, rs: (sum(any(fits(r["group"], f(n)) for n in r["n"]) for r in rs), len(rs))
public = lambda n: f"{n:04d}"

for item, size, want in (("030", 37, 5), ("032", 40, 1)):
    m = pick(item, measured="yes")
    for name, f in (("019", r019), ("023", r023), ("027/028/033/034/035", r027), ("031", r031), ("039", r039)):
        check(f"{item}, rule of {name}", score(f, m), (0, size))
    check(f"{item}, public code, as measured", score(public, m), (want, size))
    b = [r for r in m if r["part"] == "body"]
    check(f"{item}, public code, true body", score(public, b), (0, len(b)))
    check(f"{item}, public code, address", score(public, pick(item, part="address")), ((8, 9) if item == "030" else (7, 8)))
    check(f"{item}, public code, signature", score(public, pick(item, part="signature")), ((5, 5) if item == "030" else (6, 6)))

print("--- after the measure, exploratory: -032")
body = pick("032", part="body")
check("rule, places", score(zhong, body), (37, 38))
pairs = [r for r in rows if r["item"] == "032" and r["part"] == "body"]
check("rule, distinct pairs", score(zhong, pairs), (33, 34))
check("misses", [r["group"] + r["character"] for r in pairs if not score(zhong, [r])[0]], ["6857矣"])
FAMILY = list(itertools.product("tu", (1, -1), "0ab", range(10)))


def value(f, t, u, a, b):
    return (f[1] * (t if f[0] == "t" else u) + {"0": 0, "a": a, "b": b}[f[2]] + f[3]) % 10


def learn(cells):
    """Page + K; digits 3 and 4, by parity of the page: plus or minus t or u, plus 0 or a digit of the new page, plus a constant."""
    cells = [(g,) + cut(n) for g, n in cells]
    votes = collections.Counter((int(g[:2]) - p) % 100 for g, p, _, _ in cells)
    k = min(votes, key=lambda x: (-votes[x], x))
    form = {}
    for side in (0, 1):
        s = [(g, t, u) + divmod((p + k) % 100, 10) for g, p, t, u in cells if p % 2 == side and int(g[:2]) == (p + k) % 100]
        for i in (2, 3):
            form[side, i] = max(FAMILY, key=lambda f: sum(value(f, *c[1:]) == int(c[0][i]) for c in s))
    return k, form


def foretell(rule, n):
    (k, form), (p, t, u) = rule, cut(n)
    q = (p + k) % 100
    return f"{q:02d}" + "".join(str(value(form[p % 2, i], t, u, *divmod(q, 10))) for i in (2, 3))


one_out = lambda c: sum(foretell(learn(c[:i] + c[i + 1:]), n) == g for i, (g, n) in enumerate(c))
cells = [(r["group"], r["n"][0]) for r in pairs if len(r["n"]) == 1]
check("family relearned, one character left out", (one_out(cells), len(cells)), (32, 33))
rnd, ns, best = random.Random(2), [n for _, n in cells], 0
for _ in range(200):
    rnd.shuffle(ns)
    best = max(best, one_out([(g, n) for (g, _), n in zip(cells, ns)]))
print("     best of 200 shuffles, relearned each time:", best)
check("best shuffle is below 4", best < 4, True)

print("--- after the measure, exploratory: -030, digits 3-4, public pages 23 to 58")
part = [r for r in rows if r["item"] == "030" and r["part"] == "body" and r["measured"] != "struck" and r["n"] and 23 <= cut(r["n"][0])[0] <= 58]
tail = lambda n: f"{-cut(n)[1] % 10}{(cut(n)[2] + 1) % 10}"
check("tens to 10 - t, units to u + 1", (sum(fits(r["group"][2:], tail(r["n"][0])) for r in part), len(part)), (14, 16))
sys.exit(bool(failed))
