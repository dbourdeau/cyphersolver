# ABOUTME: Tests whether a letter is an arithmetic function of the three fields of a no. 617 group.
# ABOUTME: Scans linear combinations modulo N for a peaked (language-like) index of coincidence, with a shuffled control.
import collections
import itertools
import random
import re
import sys


def body(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if re.match(r"\d\d ", line):
                out += [
                    x
                    for x in re.findall(r"\b\d{5}\b", line[3:])
                    if re.fullmatch(r"[0-3]\d[1-8][0-2]\d", x)
                ]
    return [(int(x[:2]), int(x[2]), int(x[3:])) for x in out]


def ic(vals):
    c = collections.Counter(vals)
    n = len(vals)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def best(g):
    res = []
    for n in range(26, 41):
        for x, y in itertools.product(range(-3, 4), range(-3, 4)):
            res.append((ic([(a + x * c + y * b) % n for a, b, c in g]), n, x, y))
    return sorted(res, reverse=True)


def main():
    g = body(sys.argv[1])
    top = best(g)
    print("real top:", [(round(i, 4), n, x, y) for i, n, x, y in top[:6]])
    rnd = random.Random(7)
    mx = []
    for _ in range(40):
        aa = [a for a, _, _ in g]
        rnd.shuffle(aa)
        mx.append(best([(a, b, c) for a, (_, b, c) in zip(aa, g)])[0][0])
    print(
        f"shuffled-AA control, best IC per trial: max {max(mx):.4f} mean {sum(mx) / len(mx):.4f}"
    )


main()
