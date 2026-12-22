# ABOUTME: Counts the digit-field structure of the no. 617 figure groups (line / mark / position fields).
# ABOUTME: Prints field distributions, repeats and locality so the system can be identified.
import collections
import itertools
import re
import sys


def groups(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if re.match(r"\d\d ", line):
                out += re.findall(r"\b\d{5}\b", line[3:])
    return out


def main():
    g = groups(sys.argv[1])
    print("groups", len(g), "distinct", len(set(g)))
    odd = [
        (i + 1, x)
        for i, x in enumerate(g)
        if not re.fullmatch(r"[0-3]\d[12358][0-2]\d", x)
    ]
    print("outside the AA-B-CC shape (position, group):", odd)
    body = [x for x in g if re.fullmatch(r"[0-3]\d[1-8][0-2]\d", x)]
    for name, f in (
        ("AA", lambda x: x[:2]),
        ("B", lambda x: x[2]),
        ("CC", lambda x: x[3:]),
    ):
        c = collections.Counter(map(f, body))
        print(name, len(c), " ".join(f"{k}:{v}" for k, v in sorted(c.items())))
    for name, f in (
        ("AA+B", lambda x: x[:3]),
        ("AA+CC", lambda x: x[:2] + x[3:]),
        ("B+CC", lambda x: x[2:]),
    ):
        c = collections.Counter(map(f, body))
        rep = {k: v for k, v in c.items() if v > 1}
        print(
            name,
            "distinct",
            len(c),
            "repeated",
            sum(rep.values()),
            dict(sorted(rep.items())),
        )
    c = collections.Counter(body)
    print("whole-group repeats", {k: v for k, v in c.items() if v > 1})
    aa = [int(x[:2]) for x in body]
    step = sum(abs(a - b) for a, b in itertools.pairwise(aa)) / (len(aa) - 1)
    import random

    rnd = random.Random(1)
    sh = []
    for _ in range(2000):
        s = aa[:]
        rnd.shuffle(s)
        sh.append(sum(abs(a - b) for a, b in itertools.pairwise(s)) / (len(s) - 1))
    print(
        f"mean |AA step| real {step:.2f} shuffled mean {sum(sh) / len(sh):.2f} min {min(sh):.2f}"
    )


main()
