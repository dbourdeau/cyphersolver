"""Map Prabal Gupta's page-local R5523 sign labels to the shape labels of our blind R5523 transcription.
Alignment: positional on lines of equal length first, then Needleman-Wunsch on every line with a score
log P(shape | label) estimated from the equal-length lines (add-one smoothing); repeated twice.
Output: label -> shape counts, shape -> label counts, and the shape key (shape -> value of Prabal's key),
written to shape_key_R5523.tsv. Prabal's key values are read unchanged from his key table."""
import re, math, csv
from collections import Counter, defaultdict
UP = "../upstream/outside_prabal-rje_2026-11-19/"


def load_prabal():
    P = {}
    for ln in open(UP + "transcription/R5523_p1_signs.txt"):
        if ln.startswith("C"):
            t, *r = ln.split()
            P["L" + t[1:]] = r
    key = {}
    for row in csv.DictReader(open(UP + "key/R5523_p1_key.tsv"), delimiter="\t"):
        key[row["label"]] = row["value"]
    return P, key


def load_ours(path):
    H = {}
    for ln in open(path):
        if ln.startswith("L"):
            t, rest = ln.split(" ", 1)
            rest = re.sub(r"\{[^}]*\}", "", rest)
            H[t] = [x.rstrip("?") if x != "?" else x for x in rest.split() if x != "|"]
    return H


def nw(a, b, score, gap=-3.0):
    n, m = len(a), len(b)
    S = [[0.0] * (m + 1) for _ in range(n + 1)]
    T = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        S[i][0] = gap * i; T[i][0] = "u"
    for j in range(1, m + 1):
        S[0][j] = gap * j; T[0][j] = "l"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i][j], T[i][j] = max((S[i - 1][j - 1] + score(a[i - 1], b[j - 1]), "d"),
                                   (S[i - 1][j] + gap, "u"), (S[i][j - 1] + gap, "l"))
    i, j, out = n, m, []
    while i or j:
        t = T[i][j]
        if t == "d":
            out.append((a[i - 1], b[j - 1])); i -= 1; j -= 1
        elif t == "u":
            out.append((a[i - 1], None)); i -= 1
        else:
            out.append((None, b[j - 1])); j -= 1
    return out[::-1]


def main(ours="blind/R5523_blind.txt"):
    P, key = load_prabal()
    H = load_ours(ours)
    co = Counter()
    for t in P:
        if len(P[t]) == len(H[t]):
            co.update(zip(P[t], H[t]))
    for it in range(3):
        lab_tot = Counter(); shp = set(s for _, s in co)
        for (l, s), c in co.items():
            lab_tot[l] += c
        nshape = len(set(s for t in H for s in H[t]))

        def score(l, s):
            p = (co[(l, s)] + 0.1) / (lab_tot[l] + 0.1 * nshape)
            return math.log(p) + 2.5
        new = Counter(); pairs_all = []
        for t in sorted(P):
            al = nw(P[t], H[t], score)
            pairs_all.append((t, al))
            new.update((l, s) for l, s in al if l and s)
        co = new
    l2s = defaultdict(Counter); s2l = defaultdict(Counter)
    for (l, s), c in co.items():
        l2s[l][s] += c; s2l[s][l] += c
    with open("label_to_shape_R5523.tsv", "w") as f:
        f.write("prabal_label\tvalue\tshapes\n")
        for l in sorted(l2s):
            f.write(f"{l}\t{key.get(l)}\t{dict(l2s[l].most_common())}\n")
    with open("shape_key_R5523.tsv", "w") as f:
        f.write("shape\ttokens\tvalue_majority\tvalue_share\tvalues\tlabels\n")
        for s in sorted(s2l, key=lambda s: -sum(s2l[s].values())):
            vals = Counter()
            for l, c in s2l[s].items():
                vals[key.get(l, "?")] += c
            v, c = vals.most_common(1)[0]
            tot = sum(vals.values())
            f.write(f"{s}\t{tot}\t{v}\t{c / tot:.2f}\t{dict(vals.most_common())}\t{dict(s2l[s].most_common())}\n")
    with open("alignment_R5523.txt", "w") as f:
        for t, al in pairs_all:
            f.write(t + " " + " ".join(f"{l or '-'}:{s or '-'}" for l, s in al) + "\n")
    gaps = sum(1 for _, al in pairs_all for l, s in al if not (l and s))
    print("aligned; gap positions:", gaps)


if __name__ == "__main__":
    import sys
    main(*sys.argv[1:])
