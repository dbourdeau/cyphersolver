"""Recounts the figures of README.md. Exit code 1 if one differs.

    python replay.py

Not recounted: the additive key, which needs the order of the groups on the form (not published), the shuffles of the
planned measures, the agreement of the readers and the comparison with other items.
"""
import collections, csv, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
failed = 0


def rows(name):
    with open(HERE / name, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def top(votes):
    return min(votes, key=lambda z: (-votes[z], z))


def learn(places, numbers):
    """Three tables (page, tens, units) by majority, on the public number less one."""
    votes = [collections.defaultdict(collections.Counter) for _ in range(3)]
    for g, c in places:
        for n in numbers[c]:
            m = n - 1
            for v, q, y in zip(votes, (m // 100, m // 10 % 10, m % 10), (g[:2], g[2], g[3])):
                v[q][y] += 1
    return [{q: top(v) for q, v in t.items()} for t in votes]


def foretell(tables, n):
    m = n - 1
    d = [t.get(q) for t, q in zip(tables, (m // 100, m // 10 % 10, m % 10))]
    return None if None in d else "".join(d)


def score(tables, places, numbers):
    said = [(g, [w for w in (foretell(tables, n) for n in numbers[c]) if w]) for g, c in places]
    return sum(g in w for g, w in said), sum(bool(w) for _, w in said)


pairs = rows("pairs.tsv")
NUM = {r["character"]: [int(n) for n in r["public_numbers"].split()] for r in pairs if r["character"] != "?"}
full = [r for r in pairs if "?" not in r["group"] + r["character"]]
part = lambda *ps: [(r["group"], r["character"]) for r in full if r["part"] in ps for _ in range(int(r["places"]))]
one, two, sign = part("body_1"), part("body_2"), part("signature")
check("groups on the form", sum(int(r["places"]) for r in pairs), 87)
check("settled places: half 1, half 2, signature", (len(one), len(two), len(sign)), (39, 35, 4))

# As planned, the second half took in the signature, which the program had not recognised.
held = two + sign
seen = dict(one)
check("same group, same character", (sum(seen[g] == c for g, c in held if g in seen), sum(g in seen for g, _ in held)), (4, 4))
known = {c for _, c in one}
new = sorted({c: (g, c) for g, c in reversed(sorted(held)) if c not in known}.values())
# 出 and 兵 each stand twice in the second half, with two groups; the earlier place on the form is the one measured.
new = [{"出": ("3504", "出"), "兵": ("3433", "兵")}.get(c, (g, c)) for g, c in new]
rule = learn(one, NUM)
check("renumbering rule, new characters", score(rule, new, NUM), (8, 13))
check("the same without the signature (afterwards)", score(rule, [x for x in new if x not in sign], NUM), (8, 9))
check("signature in the public code", sum(int(g) in NUM[c] for g, c in sign), 4)
check("body in the public code", sum(int(g) in NUM[c] for g, c in one + two), 0)

KEY = [{}, {}, {}]
for r in rows("key.tsv"):
    i = ("page", "tens", "units").index(r["table"])
    for k, q in enumerate(range(int(r["from"]), int(r["to"]) + 1)):
        KEY[i][q] = "%02d" % (int(r["written"].split("-")[0]) + k) if i == 0 else r["written"]
body = one + two
check("rule of key.tsv, body places (fitted on them)", score(KEY, body, NUM)[0], 70)
check("rule of key.tsv, distinct pairs", (score(KEY, sorted(set(body)), NUM)[0], len(set(body))), (59, 63))
check("misses", sorted(x for x in set(body) if not score(KEY, [x], NUM)[0]),
      [("0949", "魯"), ("3564", "出"), ("5523", "兵"), ("8912", "徐")])


def left_out(numbers):
    """Leave one character out, learn the three tables on the rest."""
    k = n = 0
    for c in {c for _, c in body}:
        a, b = score(learn([x for x in body if x[1] != c], numbers), [x for x in set(body) if x[1] == c], numbers)
        k, n = k + a, n + b
    return k, n


got = left_out(NUM)
check("tables without formula, one character left out: agree, foretold", got, (30, 34))
rnd, chars, best = random.Random(700039), sorted({c for _, c in body}), 0
for _ in range(200):
    q = chars[:]
    rnd.shuffle(q)
    best = max(best, left_out({a: NUM[b] for a, b in zip(chars, q)})[0])
check("best of 200 shuffles", best, 0)
sys.exit(bool(failed))
