"""Recounts the figures of README.md from the pairs. Exit code 1 if one differs.

    python replay.py

A group may hold "?" for a digit hidden under the ink; it fits a number when every visible digit fits. The place of each
pair on the form is not published, so the held-out test of the rule in item 019 is recounted here over all places of
characters absent from the learning half, not over the first place of each one as in the README.
"""
import collections, csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUN = HERE.parents[1] / "targets" / "sunyatsen"
DIGIT = "0564738291"
failed = 0


def rows(path, sep="\t"):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter=sep))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def fits(group, number):
    return all(a == b for a, b in zip(group, number) if a != "?")


def rule(n):
    """Public number (0001 to 8900) to group of item 019."""
    m = int(n) - 1
    i = m // 100 + 1
    if m < 0 or i > 89:
        return "xxxx"
    return f"{9 - i // 9}{'987653210'[i % 9]}{DIGIT[m // 10 % 10]}{DIGIT[m % 10]}"


def count(rs, f):
    """(places that fit, places), then the same for groups with all four digits."""
    out = [0, 0, 0, 0]
    for group, numbers, k in rs:
        good = any(fits(group, f(n)) for n in numbers)
        out[0] += k * good
        out[1] += k
        if "?" not in group:
            out[2] += k * good
            out[3] += k
    return tuple(out)


NUM = {}
for name in ("tw.csv", "cn.csv"):
    for r in rows(SUN / name, ","):
        NUM.setdefault(r["character"], set()).update(r["code"].split())
P = {}
for item in ("017", "018", "019"):
    for r in rows(HERE / f"pairs_{item}.tsv"):
        numbers = [] if r["public_numbers"] == "-" else r["public_numbers"].split()
        if not NUM.get(r["character"], set()) <= set(numbers):
            check("public numbers of " + r["character"], numbers, sorted(NUM[r["character"]]))
        if numbers:
            P.setdefault((item, r["part"]), []).append((r["group"], numbers, int(r["places"])))

public = lambda n: n
for item, part, want in (
    ("017", "address", (19, 23, 2, 3)), ("017", "body_learned", (105, 116, 8, 8)), ("017", "body_held_out", (103, 116, 2, 3)),
    ("018", "address", (13, 13, 0, 0)), ("018", "body_learned", (69, 77, 5, 5)), ("018", "body_held_out", (79, 92, 5, 5)),
    ("019", "address", (3, 5, 0, 0)), ("019", "body_learned", (0, 117, 0, 71)), ("019", "body_held_out", (0, 117, 0, 43)),
):
    check(f"{item} {part}, public code", count(P[item, part], public), want)
body = P["019", "body_learned"] + P["019", "body_held_out"]
check("019 body, formula", count(body, rule), (202, 234, 94, 114))
rnd, best = random.Random(1), 0
flat = [(g, n) for g, n, k in body for _ in range(k)]
for _ in range(200):
    ns = [n for _, n in flat]
    rnd.shuffle(ns)
    best = max(best, count([(g, n, 1) for (g, _), n in zip(flat, ns)], rule)[0])
check("019 body, formula, best of 200 shuffles is at most 10", best <= 10, True)
for item in ("017", "018"):
    got = count(P[item, "body_learned"] + P[item, "body_held_out"], rule)[0]
    check(f"{item} body, formula of 019 (chance level)", got, {"017": 1, "018": 2}[item])

# item 019: tables learned by vote on the earlier half only
votes = collections.defaultdict(collections.Counter)
for g, ns, k in P["019", "body_learned"]:
    m = int(ns[0]) - 1
    if "?" not in g[:2]:
        votes["page", m // 100][g[:2]] += k
    for name, d, i in (("tens", g[2], m // 10 % 10), ("units", g[3], m % 10)):
        if d != "?":
            votes[name, i][d] += k
table = {k: min(v, key=lambda z: (-v[z], z)) for k, v in votes.items()}
seen = {ns[0] for _, ns, _ in P["019", "body_learned"]}
hit = total = 0
for g, ns, k in P["019", "body_held_out"]:
    m = int(ns[0]) - 1
    keys = [("page", m // 100), ("tens", m // 10 % 10), ("units", m % 10)]
    if ns[0] not in seen and "?" not in g[:2] and all(x in table for x in keys):
        total += k
        hit += k * fits(g, "".join(table[x] for x in keys))
check("019 held out, new characters, learned tables, all places", (hit, total), (47, 55))
for r in rows(HERE / "key_019.tsv"):
    i = int(r["index"])
    want = rule(i * 100 + 1)[:2] if r["part"] == "page" else DIGIT[i]
    if r["by_formula"] != want:
        check("key " + r["part"] + r["index"], r["by_formula"], want)
sys.exit(1 if failed else 0)
