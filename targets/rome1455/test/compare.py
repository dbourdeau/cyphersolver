"""Align two sign transcriptions line by line (Needleman-Wunsch on labels; '?' suffix ignored for matching)
and list every disagreement with its line, the token index in each reading and the part number."""
import sys, re


def load(path):
    out = {}
    for ln in open(path):
        if not ln.startswith("L"):
            continue
        tag, rest = ln.split(" ", 1)
        rest = re.sub(r"\{[^}]*\}", " ", rest)
        toks, part = [], 1
        for t in rest.split():
            if t == "|":
                part += 1
                continue
            toks.append((t, part))
        out[tag] = toks
    return out


def base(t):
    return t.rstrip("?") if t not in ("?",) else t


def align(a, b):
    n, m = len(a), len(b)
    S = [[0] * (m + 1) for _ in range(n + 1)]
    P = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        S[i][0] = -i; P[i][0] = "u"
    for j in range(1, m + 1):
        S[0][j] = -j; P[0][j] = "l"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d = S[i - 1][j - 1] + (2 if base(a[i - 1][0]) == base(b[j - 1][0]) else -1)
            u = S[i - 1][j] - 1; l = S[i][j - 1] - 1
            S[i][j], P[i][j] = max((d, "d"), (u, "u"), (l, "l"))
    i, j, pairs = n, m, []
    while i or j:
        p = P[i][j]
        if p == "d":
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif p == "u":
            pairs.append((i - 1, None)); i -= 1
        else:
            pairs.append((None, j - 1)); j -= 1
    return pairs[::-1]


def main(pa, pb):
    A, B = load(pa), load(pb)
    tot = agree = 0
    diffs = []
    for tag in sorted(set(A) | set(B)):
        a, b = A.get(tag, []), B.get(tag, [])
        for i, j in align(a, b):
            tot += 1
            ta = a[i][0] if i is not None else "-"
            tb = b[j][0] if j is not None else "-"
            if i is not None and j is not None and base(ta) == base(tb):
                agree += 1
            else:
                part = a[i][1] if i is not None else b[j][1]
                ctx = " ".join(x[0] for x in a[max(0, (i or 0) - 3):(i or 0) + 4]) if a else ""
                diffs.append((tag, part, i, j, ta, tb, ctx))
    print(f"aligned positions {tot}, agree {agree} ({agree / tot:.3f}), differ {tot - agree}")
    for d in diffs:
        print("%s part %d  A#%s B#%s  A=%s  B=%s   [A context: %s]" % d)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
