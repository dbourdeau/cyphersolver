"""Whole-letter alignment of Levis 10 Nov 1759 figures to the period decipherment, to grow code W.

Usage: python3 -I align_w2.py KEY1757.tsv FIGURES.tsv GLOSS.tsv OUTDIR

Method (adapted from deep_2026-11-12/montcalm/scripts/walign.py, same cost model):
- all figure groups of pp. 307-318 in order (groups with '?' kept as unknown and never valued);
- the gloss of the same pages joined and normalised to a-z;
- banded dynamic programming (band +-BAND chars round the proportional diagonal) segments the gloss into one
  substring per group: a group with a value costs 0 if the substring equals it, 6+0.2L otherwise;
  a group without a value takes any 1-14 chars at 1+0.15L; a group may be null (3.0); a gloss char may be
  skipped (1.5);
- pass 1 uses the 1757 table; pass 2 adds every new group whose pass-1 occurrences all agree, and realigns;
  the reported values are from the final pass.
Outputs: OUTDIR/alignment.tsv (one row per group occurrence), OUTDIR/new_groups.tsv (evidence summary),
OUTDIR/known_check.tsv (how 1757 values fared).
"""
import sys, re, os, unicodedata, collections, json

BAND = 1300
import difflib, os as _os
UMAX = int(_os.environ.get("UMAX", "14"))
UCOST = float(_os.environ.get("UCOST", "0.15"))
FUZZY = _os.environ.get("FUZZY", "0") == "1"


def norm(s):
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", s)


def load_key(path):
    key = {}
    for i, line in enumerate(open(path, encoding="utf-8")):
        if i == 0:
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 2 or not p[0].strip().isdigit():
            continue
        best, bc = None, -1
        for part in p[1].split(";"):
            m = re.match(r"\s*(.*?)\s*\((\d+)\)\s*$", part)
            if m and int(m.group(2)) > bc and norm(m.group(1)):
                best, bc = norm(m.group(1)), int(m.group(2))
        if best:
            key[p[0].strip()] = best
    return key


def rows(path):
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        p = line.rstrip("\n").split("\t")
        yield p[0], int(p[1]), p[2]


def align(G, text, T):
    n, m = len(G), len(text)
    INF = float("inf")
    D = [dict() for _ in range(n + 1)]
    B = [dict() for _ in range(n + 1)]

    def lo_hi(i):
        c = int(i * m / n)
        return max(0, c - BAND), min(m, c + BAND)

    lo0, hi0 = lo_hi(0)
    D[0][0] = 0.0
    for j in range(1, hi0 + 1):
        D[0][j] = D[0][j - 1] + 1.5
        B[0][j] = ("skip", 0, j - 1)
    for i in range(1, n + 1):
        g = G[i - 1]
        v = T.get(g)
        lo, hi = lo_hi(i)
        Di, Bi, Dp = D[i], B[i], D[i - 1]
        for j in range(lo, hi + 1):
            best, bb = Dp.get(j, INF) + 3.0, ("null", i - 1, j)
            if j - 1 in Di and Di[j - 1] + 1.5 < best:
                best, bb = Di[j - 1] + 1.5, ("skip", i, j - 1)
            for L in range(1, min(14 if v is not None else UMAX, j) + 1):
                prev = Dp.get(j - L)
                if prev is None:
                    continue
                if v is not None:
                    sub = text[j - L:j]
                    if sub == v:
                        c = 0.0
                    elif FUZZY and difflib.SequenceMatcher(None, sub, v).ratio() >= 0.6:
                        c = 2.0
                    else:
                        c = 6.0 + 0.2 * L
                else:
                    c = 1.0 + UCOST * L
                if prev + c < best:
                    best, bb = prev + c, ("grp", i - 1, j - L)
            Di[j], Bi[j] = best, bb
    i, j = n, m
    segs = [None] * n
    while i > 0 or j > 0:
        t, pi, pj = B[i][j]
        if t == "grp":
            segs[i - 1] = (pj, j)
        elif t == "null":
            segs[i - 1] = (j, j)
        i, j = pi, pj
    return segs


def main():
    keyp, figp, glp, outd = sys.argv[1:5]
    # optional: EXCLUDE=page.line-page.line (inclusive) figure lines with no gloss (left out of the alignment)
    excl = None
    if len(sys.argv) > 5:
        a, b = sys.argv[5].split("-")
        excl = (tuple(map(int, a.split("."))), tuple(map(int, b.split("."))))
    os.makedirs(outd, exist_ok=True)
    key = load_key(keyp)
    G, where = [], []
    for pg, ln, t in rows(figp):
        if excl and excl[0] <= (int(pg), ln) <= excl[1]:
            continue
        for k, g in enumerate(t.split()):
            G.append(g if g.isdigit() else "?" + g)  # '?x' never has a value
            where.append(f"{pg}.{ln}.{k + 1}")
    text = norm(" ".join(t for _, _, t in rows(glp)))
    T = dict(key)
    for npass in (1, 2):
        segs = align(G, text, T)
        occ = collections.defaultdict(list)
        for idx, g in enumerate(G):
            if g in key or g.startswith("?"):
                continue
            a, b = segs[idx]
            occ[g].append(text[a:b])
        if npass == 1:
            for g, vs in occ.items():
                if len(set(vs)) == 1 and vs[0]:
                    T[g] = vs[0]
    # outputs from final pass
    with open(os.path.join(outd, "alignment.tsv"), "w", encoding="utf-8", newline="") as f:
        f.write("pos\tgroup\tsource_of_value\taligned_gloss\tleft_context\tright_context\n")
        for idx, g in enumerate(G):
            a, b = segs[idx]
            src = "1757" if g in key else ("unread" if g.startswith("?") else "new")
            f.write(f"{where[idx]}\t{g}\t{src}\t{text[a:b]}\t{text[max(0, a - 12):a]}\t{text[b:b + 12]}\n")

    # anchoring: a new-group occurrence is 'anchored' if both neighbours are 1757 groups whose substring equals their value
    def ok_known(i):
        if i < 0 or i >= len(G) or G[i] not in key:
            return False
        a, b = segs[i]
        return text[a:b] == key[G[i]]

    occd = collections.defaultdict(list)
    for idx, g in enumerate(G):
        if g in key or g.startswith("?"):
            continue
        a, b = segs[idx]
        occd[g].append((where[idx], text[a:b], ok_known(idx - 1) and ok_known(idx + 1)))
    with open(os.path.join(outd, "new_groups.tsv"), "w", encoding="utf-8", newline="") as f:
        f.write("group\tvalue\toccurrences\tagreeing\tanchored_occurrences\tgrade\tall_values\tpositions\n")
        for g in sorted(occd, key=int):
            vals = collections.Counter(v for _, v, _ in occd[g])
            top, cnt = vals.most_common(1)[0]
            n_occ = len(occd[g])
            anch = sum(1 for _, v, a in occd[g] if a and v == top)
            if not top:
                grade = "no value (null in alignment)"
            elif len(vals) > 1:
                grade = "conflict"
            elif n_occ >= 2:
                grade = "several witnesses"
            else:
                grade = "single witness"
            f.write(f"{g}\t{top}\t{n_occ}\t{cnt}\t{anch}\t{grade}\t"
                    f"{'; '.join(f'{v or chr(8709)} ({c})' for v, c in vals.most_common())}\t"
                    f"{' '.join(p for p, _, _ in occd[g])}\n")
    # 1757 values: agreement in this letter
    kc = collections.defaultdict(lambda: [0, 0])
    for idx, g in enumerate(G):
        if g in key:
            a, b = segs[idx]
            kc[g][0] += 1
            kc[g][1] += text[a:b] == key[g]
    tot = sum(v[0] for v in kc.values())
    agr = sum(v[1] for v in kc.values())
    with open(os.path.join(outd, "known_check.tsv"), "w", encoding="utf-8", newline="") as f:
        f.write("group\tvalue_1757\toccurrences\tmatching\n")
        for g in sorted(kc, key=int):
            f.write(f"{g}\t{key[g]}\t{kc[g][0]}\t{kc[g][1]}\n")
    summ = {"groups": len(G), "gloss_chars": len(text), "known_occ": tot, "known_matching": agr,
            "new_distinct": len(occd), "new_occ": sum(len(v) for v in occd.values())}
    print(json.dumps(summ))
    json.dump(summ, open(os.path.join(outd, "summary.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
