#!/usr/bin/env python3
"""Align the cipher groups of K 255 (Stenbock to Ulrika Eleonora, 1714) with the period decipherment, word by word.

Input: Kvant's corpus D (groups and period decipherment, two AI readers, adjudicated). Clear words are left out on both sides.
A monotone dynamic programme gives every group a stretch of the period text. See PROTOCOL.md for the rules of the count.
"""
import collections, csv, functools, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE.parent
ROOT = T.parents[1]
D = ROOT / "research/kvant_zenodo_2026-12-05/stenbock1714/D_corpus/D"
FRENCH = {"178H", "179V", "179H", "180V", "180H", "207H", "208V", "208H", "209-"}
HELDOUT = {"178V", "192H"}
BAND = 160         # characters either side of the expected diagonal (45 in the frozen version, see PROTOCOL.md, Deviation)
LMAX = 16          # longest stretch one group can take


def letters(s):
    return re.sub(r"[^a-zåäö]", "", s.lower().replace("é", "e").replace("ü", "y"))


def orth(s):
    """Spelling variants of the time that are not counted as differences."""
    s = re.sub(r"(?<=[aeouåäö])h(?=[lmnrt])", "", letters(s)).replace("w", "v").replace("ey", "ei").replace("j", "i").replace("ck", "k").replace("c", "k").replace("q", "k").replace("z", "s")
    return re.sub(r"(.)\1+", r"\1", s)


def clean(code):
    return code.strip()


def load():
    """{page side: (groups [(row, code)], words [(raw, letters, doubtful)])}, Swedish and French."""
    pages = {}
    for f in sorted(D.glob("A0073659_*.tsv")):
        p = int(f.stem[-3:])
        for r in csv.reader(open(f, encoding="utf-8"), delimiter="\t"):
            if not r or r[0] == "rad" or r[1] != "CH":
                continue
            r += [""] * (4 - len(r))
            side = r[0][0] if r[0][0] in "VH" else "-"
            g, w = pages.setdefault(f"{p}{side}", ([], []))
            g.append((r[0], clean(r[2])))
            if r[3] and r[3] != "^":
                w.extend(re.sub(r"\[[^\]]*\]", "", r[3]).split())   # [..] = note of the transcriber
    out = {}
    for k, (g, w) in pages.items():
        words, i = [], 0
        while i < len(w):
            x = w[i]
            while re.search(r"[-=]\??$", x) and i + 1 < len(w) and letters(x):      # word broken at a row end
                i += 1
                x = re.sub(r"[-=]\??$", "?" if x.endswith("?") else "", x) + w[i]
            i += 1
            if letters(x):
                words.append((x, letters(x), "?" in x or "#" in x))
        out[k] = (g, words)
    return out


@functools.lru_cache(maxsize=2_000_000)
def dist(a, b):
    a, b = orth(a) or a, orth(b)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def cost(value, seg):
    if value is None:                                   # code without a value
        return 0.9 + 0.25 * abs(len(seg) - 2) if seg else 1.6
    if not seg:
        return 0.3 + 0.8 * len(value)
    return dist(value, seg) - 0.15 * (dist(value, seg) == 0) * len(seg)


def align(groups, words, key):
    """-> [(start, end)] in the joined letters of the period text, one per group."""
    text = "".join(w for _, w, _ in words)
    n, m = len(groups), len(text)
    est = [0.0]
    for _, c in groups:
        v = key.get(c)
        est.append(est[-1] + (len(v) if v is not None else 2.2))
    sc = m / est[-1] if est[-1] else 0
    INF = 1e9
    prev = {0: 0.0}
    back = []
    for i, (_, c) in enumerate(groups):
        v = key.get(c)
        mid = est[i + 1] * sc
        lo, hi = max(0, int(mid - BAND)), min(m, int(mid + BAND))
        cur, bk = {}, {}
        top = min(LMAX, (len(v) + 4) if v is not None else 9)
        best_del = None
        for j in range(lo, hi + 1):
            b, bj = INF, None
            for L in range(0, min(top, j) + 1):
                q = prev.get(j - L)
                if q is None:
                    continue
                x = q + cost(v, text[j - L:j])
                if x < b:
                    b, bj = x, j - L
            # letters of the period text that no group accounts for
            if j - 1 in cur and cur[j - 1] + 0.95 < b:
                b, bj = cur[j - 1] + 0.95, ("skip", j - 1)
            if bj is not None:
                cur[j], bk[j] = b, bj
        prev = cur
        back.append(bk)
    # groups or letters left at the end are allowed at the cost of the gap
    j = min(prev, key=lambda j: prev[j] + 0.95 * (m - j))
    spans = []
    for i in range(n - 1, -1, -1):
        while isinstance(back[i][j], tuple):
            j = back[i][j][1]
        s = back[i][j]
        spans.append((s, j))
        j = s
    return spans[::-1]


def by_word(groups, words, spans):
    """Each word with the groups that spell it. A group belongs to the word holding most of its stretch; a group with an
    empty stretch goes with the word it falls in, or stands alone (None) between two words."""
    ends, pos = [], 0
    for _, w, _ in words:
        ends.append((pos, pos + len(w)))
        pos += len(w)
    out = [[] for _ in words]
    alone = []
    k = 0
    for gi, (s, e) in enumerate(spans):
        best, bo = None, 0
        for wi in range(max(0, k - 1), len(words)):
            a, b = ends[wi]
            if a > e:
                break
            o = min(b, e) - max(a, s)
            if o > bo:
                best, bo = wi, o
            elif s == e and a < s < b:
                best = wi
        if best is None:
            alone.append((gi, s))
        else:
            out[best].append(gi)
            k = best
    return out, alone
