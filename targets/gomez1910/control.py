"""Replay the two measurements of the table against clear texts of the time, in the order they were made.

    python control.py                 both measurements with their 200 control tables each (under a minute)
    python control.py --no-controls   the scores only (seconds)
    python control.py --others        also the four other telegrams (descriptive, no verdict)

Measurement 1  table built from 4787 and 4408-4409, tested on 4581-4582. Not reached.
Measurement 2  table built from 4787, 4408-4409 and 4581-4582, tested on 1673-1674 against the clear telegram 1644. Reached.
Both criteria were written and hashed beforehand (freeze.hash.txt): score S at least 0.85 AND at least 0.30 above the best of
200 tables with the same cells and the letters shuffled among them. The two scores are not defined alike (see score1, score2).
"""
import pathlib, random, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode, derive_key

N = 200


def fold(s):
    s = unicodedata.normalize("NFC", s).lower().replace("ñ", "\1")
    s = unicodedata.normalize("NFD", s)
    return "".join("ñ" if c == "\1" else c for c in s if c == "\1" or c.isalnum() and c.isascii())


def clear(folio):
    t = "\n".join(l for l in decode.text(f"texts/{folio}_contemporary.txt").splitlines() if l[:1] != "#")
    return [x for x in map(fold, t.split()) if x]


def align(a, b):
    n, m = len(a), len(b)
    D = [list(range(m + 1))]
    for i in range(1, n + 1):
        p, q, x = D[-1], [i], a[i - 1]
        for j in range(1, m + 1):
            q.append(min(p[j - 1] + (x != b[j - 1]), p[j] + 1, q[j - 1] + 1))
        D.append(q)
    i, j, P = n, m, []
    while i or j:
        if i and j and D[i][j] == D[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            i -= 1; j -= 1; P.append((i, j))
        elif i and D[i][j] == D[i - 1][j] + 1:
            i -= 1; P.append((i, None))
        else:
            j -= 1; P.append((None, j))
    return P[::-1]


def lettered(words):
    return [c for w in words for c in w], [x for x, w in enumerate(words) for _ in w]


def score1(st, K, words):
    """S = groups with the right letter in a word of the clear with at most one error / all groups."""
    a = [K.get(v, "?") if k == "g" else v for k, v in st]
    b, w = lettered(words)
    err, hit, last = [0] * len(words), {}, None
    for i, j in align(a, b):
        if j is not None:
            last = w[j]
            if i is None or a[i] != b[j]: err[last] += 1
            if i is not None and st[i][0] == "g": hit[i] = (a[i] == b[j], last)
        elif st[i][0] == "g":
            hit[i] = (False, None)
            if last is not None: err[last] += 1
    n = sum(k == "g" for k, _ in st)
    return sum(1 for h, x in hit.values() if h and err[x] <= 1), n, sorted(x[0] for x in hit.values()).count(True)


def score2(st, K, words):
    """S = groups with the right letter / groups counted. Not counted: groups with a digit hidden by an overwritten letter.
    (The frozen program could also leave out wrong groups that touch a number written in figures in the clear; it never did.)"""
    a, own, G = [], [], []
    for k, v in st:
        if k == "c":
            a.append(v); own.append(None)
        else:
            for c in K.get(v, "?"):
                a.append(c); own.append(len(G))
            G.append(v)
    b, w = lettered(words)
    good, err, has, last = [True] * len(G), [0] * len(words), set(), None
    for i, j in align(a, b):
        g = own[i] if i is not None else None
        ok = i is not None and j is not None and a[i] == b[j]
        if j is not None:
            last = w[j]
            if not ok: err[last] += 1
            if g is not None: has.add(last)
        elif last is not None:
            err[last] += 1
        if g is not None and not ok: good[g] = False
    den = [g for g in range(len(G)) if G[g] != "##"]
    wrong = [g + 1 for g in den if not good[g]]
    return sum(good[g] for g in den), len(den), wrong, sum(err[x] == 0 for x in has), len(has)


def stream(doc):
    return [x for c, t in decode.tokens(doc) for x in ([("c", ch) for ch in fold(t)] if c else [("g", decode.bare(t))])]


def stream_4581():
    """The digits as they stood at measurement 1 (three were corrected on the image afterwards)."""
    out = []
    for r in derive_key.witnesses():
        if r["folio"] == "4581":
            out += [("c", ch) for ch in fold(r["cipher"])] if r["pos"] == "-" else [("g", r["cipher"] if r["measured_as"] == "-" else r["measured_as"])]
    return out


def controls(rows, fn, seed):
    cell = {(r[2], r[3]): r[1] for r in rows}
    ks, rng, best = sorted(cell), random.Random(seed), 0
    for _ in range(N):
        v = [cell[k] for k in ks]
        rng.shuffle(v)
        M = dict(zip(ks, v))
        h, n = fn({r[0]: M[(r[2], r[3])] for r in rows})[:2]
        best = max(best, h / n)
    return best


def verdict(S, best):
    return "reached" if S >= .85 and S - best >= .30 else "NOT reached"


if __name__ == "__main__":
    ctl = "--no-controls" not in sys.argv
    t1 = derive_key.build(["4787", "4408"])
    s1, w1 = stream_4581(), clear("4581")
    h, n, letters = score1(s1, {r[0]: r[1] for r in t1}, w1)
    assert (len(t1), h, n, letters) == (63, 58, 95, 83), (len(t1), h, n, letters)
    print(f"measurement 1, 4581-4582, table of {len(t1)} groups: S = {h}/{n} = {h/n:.4f} (same letters {letters}/{n})")
    if ctl:
        b = controls(t1, lambda K: score1(s1, K, w1), 20261230)
        print(f"   best of {N} controls {b:.4f}, gap {h/n-b:.4f}: criterion {verdict(h/n, b)}")
        assert f"{b:.4f}" == "0.0632"
    t2 = derive_key.build(["4787", "4408", "4581"])
    K2 = {r[0]: r[1] for r in t2}
    s2, w2 = stream("1673"), clear("1644")
    h, n, wrong, we, wt = score2(s2, K2, w2)
    assert (len(t2), h, n, we, wt) == (72, 366, 379, 54, 67), (h, n, we, wt)
    print(f"measurement 2, 1673-1674 against 1644, table of {len(t2)} groups: S = {h}/{n} = {h/n:.4f}, words {we} of {wt}; wrong groups {wrong}")
    if ctl:
        b = controls(t2, lambda K: score2(s2, K, w2), 20261231)
        print(f"   best of {N} controls {b:.4f}, gap {h/n-b:.4f}: criterion {verdict(h/n, b)}")
        assert f"{b:.4f}" == "0.2559"
    if "--others" in sys.argv:
        for d, want in (("1750", (76, 77)), ("2501", (11, 11)), ("4190", (75, 76)), ("5083", (86, 87))):
            s, w = stream(d), clear(d)
            h, n, wrong, we, wt = score2(s, K2, w)
            assert (h, n) == want, (d, h, n)
            print(f"   {d}: {h}/{n} letters, {we} of {wt} words" + (f", best control {controls(t2, lambda K: score2(s, K, w), 20261231):.4f}" if ctl else ""))
