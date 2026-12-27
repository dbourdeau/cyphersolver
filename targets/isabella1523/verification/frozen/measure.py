"""Learn the key from lines 1-8 of c. 574 against c. 573, or measure a frozen key on lines 9-15.

usage: measure.py learn CIPHER CLEAR KEYOUT
       measure.py test  CIPHER CLEAR KEY

Signs in {..} (blotted) are skipped. Clear words of the cipher sheet are in [..].
"""
import collections
import math
import random
import re
import sys

SPLIT_LINE = 8          # cipher lines 1-8 teach, lines 9-15 are held out
SPLIT_WORD = "giorni"   # first clear word of the held-out part, in c. 573


def norm(s):
    s = s.replace("[...]", " ").replace("[?]", "").lower()
    s = s.replace("v", "u").replace("j", "i")
    return re.sub(r"[^a-z]", "", s)


def stream(path, lo, hi):
    out = []
    for line in open(path, encoding="utf-8").read().splitlines()[lo:hi]:
        for m in re.finditer(r"\[([^\]]*)\]|\{([^}]*)\}|(\S+)", line):
            if m.group(1) is not None:
                out += [("c", ch) for ch in norm(m.group(1))]
            elif m.group(3):
                out.append(("s", m.group(3)))
    return out


def clear(path, part):
    t = open(path, encoding="utf-8").read().replace("-\n", "").replace("\n", " ")
    i = t.index(SPLIT_WORD)
    return norm(t[:i] if part == "learn" else t[i:])


def align(st, pl, prob):
    n, m, inf = len(st), len(pl), 1e9
    D = [[inf] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            d = D[i][j]
            if d >= inf:
                continue
            if j < m and d + 4 < D[i][j + 1]:
                D[i][j + 1], B[i][j + 1] = d + 4, (i, j)
            if i == n:
                continue
            k, x = st[i]
            for L in (0, 1, 2):
                if j + L > m or (k == "c" and L == 2):
                    break
                v = pl[j:j + L]
                if k == "c":
                    c = 4 if L == 0 else (0.05 if v == x else 5)
                else:
                    c = prob(x, v)
                if d + c < D[i + 1][j + L]:
                    D[i + 1][j + L], B[i + 1][j + L] = d + c, (i, j)
    out, i, j = [], n, m
    while (i, j) != (0, 0):
        a, b = B[i][j]
        if a < i:
            out.append((st[a], pl[b:j]))
        i, j = a, b
    return out[::-1]


PRIOR = {0: 0.02, 1: 0.90, 2: 0.08}


def learn(st, pl):
    cnt = {}
    freq = collections.Counter(pl)

    def prob(x, v):
        base = PRIOR[len(v)]
        if v:
            base *= math.prod(freq[ch] / len(pl) for ch in v) ** (1 / len(v))
        c = cnt.get(x, collections.Counter())
        return -math.log((c[v] + 0.5 * base) / (sum(c.values()) + 0.5))

    al = []
    for _ in range(40):
        al = align(st, pl, prob)
        new = {}
        for (k, x), v in al:
            if k == "s":
                new.setdefault(x, collections.Counter())[v] += 1
        if new == cnt:
            break
        cnt = new
    return cnt, al


def decode(st, key):
    out = []
    for k, x in st:
        if k == "c":
            out.append((x, 0))
        else:
            out += [(ch, 1) for ch in key.get(x, "?")]
    return out


def score(dec, pl):
    """Edit-distance alignment; cipher-derived letters that fall on the same letter of c. 573."""
    n, m = len(dec), len(pl)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j - 1] + (dec[i - 1][0] != pl[j - 1]),
                          D[i - 1][j] + 1, D[i][j - 1] + 1)
    i, j, ok = n, m, 0
    tot = sum(f for _, f in dec)
    while i and j:
        if D[i][j] == D[i - 1][j - 1] + (dec[i - 1][0] != pl[j - 1]):
            if dec[i - 1][1] and dec[i - 1][0] == pl[j - 1]:
                ok += 1
            i, j = i - 1, j - 1
        elif D[i][j] == D[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return ok, tot


def main():
    mode, c, p, k = sys.argv[1:5]
    if mode == "learn":
        cnt, al = learn(stream(c, 0, SPLIT_LINE), clear(p, "learn"))
        with open(k, "w", encoding="utf-8") as f:
            f.write("sign\tvalue\tuses\tother\n")
            for x in sorted(cnt):
                (v, n), *rest = cnt[x].most_common()
                other = ", ".join("%s:%d" % (a or "(null)", b) for a, b in rest)
                f.write("%s\t%s\t%d/%d\t%s\n" % (x, v or "(null)", n, sum(cnt[x].values()), other))
        print("signs", len(cnt), "| cipher signs aligned", sum(a[0][0] == "s" for a in al))
        return
    key = {}
    for line in open(k, encoding="utf-8").read().splitlines()[1:]:
        a, b = line.split("\t")[:2]
        key[a] = "" if b == "(null)" else b
    st, pl = stream(c, SPLIT_LINE, None), clear(p, "test")
    ok, tot = score(decode(st, key), pl)
    real = ok / tot
    rng, names, ctrl = random.Random(20261226), sorted(key), []
    for _ in range(200):
        vals = [key[x] for x in names]
        rng.shuffle(vals)
        a, b = score(decode(st, dict(zip(names, vals))), pl)
        ctrl.append(a / b)
    ctrl.sort()
    print("held-out signs:", sum(t == "s" for t, _ in st),
          "| not in key:", [x for t, x in st if t == "s" and x not in key])
    print("letters matched: %d/%d = %.3f" % (ok, tot, real))
    print("200 shuffled keys: median %.3f, best %.3f" % (ctrl[100], ctrl[-1]))
    print("bar (>= 0.85 and >= best + 0.30):",
          "MET" if real >= 0.85 and real >= ctrl[-1] + 0.30 else "NOT MET")
    print("decoded (clear words in capitals):",
          "".join(ch if f else ch.upper() for ch, f in decode(st, key)))


if __name__ == "__main__":
    main()
