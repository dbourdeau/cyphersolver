#!/usr/bin/env python3
"""Pure-stdlib reproducible diagnostics and equal-effort controls (Models A-F)
for delahuerta1924no20 (cyphersolver catalogue 11464, Colmex MX CM_CFCE_0020_0810 PDF p. 45),
including corrected sibling PDF p. 46 (catalogue 11465, 92607, 08572 ditto dedup, PRIMARY k=65/66
55314 ditto-deleted alignment, secondary k=104 comparison, N=262 joint), CM_CFCE_0020_1739
Num 407 BTXZ reproduction, and Model F realistic Half-1-skewed planted Spanish controls.

Modes:
  python reproduce_controls.py          # deterministic summary (0 disk writes)
  python reproduce_controls.py --verify # identical JSON check (0 disk writes)
  python reproduce_controls.py --full   # full JSON including Models A-F controls (0 disk writes)
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter
from itertools import combinations

# Dual-pass pixel-verified p. 45 (catalogue 11464, 157 tokens, 3 segments)
P45_SEG1 = [
    45,42,26,
    82,58,50,14,64,27,74,8,83,14,22,20,80,16,38,1,13,96,19,
    9,79,75,96,8,46,82,37,9,71,14,88,11,64,54,92,19,27,58,
    73,56,8,26,98,12,81,68,20,39,98,20,76,49,90,66,73,14,61,
    6,36,35,77,57,13,96,71,76,90,39,81,40,82,65,69,12,
]
P45_SEG2 = [
    52,53,79,57,79,63,34,77,1,92,44,57,69,34,77,7,19,51,
    13,97,2,14,97,39,51,93,65,84,62,13,98,57,48,16,46,85,62,
    58,36,20,64,27,44,48,78,27,63,73,13,51,16,13,96,
]
P45_SEG3 = [
    61,14,22,95,87,34,63,70,6,51,45,38,81,84,38,35,44,14,
    90,12,70,39,19,90,65,15,70,
]
P45_SEGS = [P45_SEG1, P45_SEG2, P45_SEG3]
P45_ALL = P45_SEG1 + P45_SEG2 + P45_SEG3

# Corrected p. 46 (catalogue 11465, no. 223, 28 Feb 1924): 29x5+2085=149 digits before punto,
# Line 4 Group 4 = 92607 (verified 6x), ditto 08572 removed once in Part 2 (62 digits = 31 codes).
P46_PART1_RAW = (
    "1607362909279613312026141"
    "0461820130512263748141922080540152737261"
    "5531423922231349260722142151488569607128"
    "2039261658493584192459461274132705572618"
    "2085"
)
# PRIMARY alignment: k=65/66 (L3->L4 wrap, deleting one ditto-doubled '5' from 55314)
P46_P1_K65_DIGS = P46_PART1_RAW[:65] + P46_PART1_RAW[66:]
P46_P1_K65 = [int(P46_P1_K65_DIGS[i:i + 2]) for i in range(0, 148, 2)]   # 74 clean tokens

# Secondary even-index boundary candidate: k=104 (L4->L5 wrap, 960712[8]203926)
P46_P1_PRE_104 = [int(P46_PART1_RAW[i:i + 2]) for i in range(0, 104, 2)]
P46_P1_POST_104 = [int(P46_PART1_RAW[i:i + 2]) for i in range(105, 149, 2)]
P46_P1_K104 = P46_P1_PRE_104 + P46_P1_POST_104

P46_P2_DEDUP = [
    40,19,32,13,46,8,57,24,25,32,7,19,24,58,43,33,85,11,76,31,56,7,42,63,26,39,76,4,90,59,92
]  # 31 tokens (08572 ditto deduplicated)
P46_SEGS = [P46_P1_K65, P46_P2_DEDUP]
P46_ALL = P46_P1_K65 + P46_P2_DEDUP  # 105 tokens

JOINT_SEGS = P45_SEGS + P46_SEGS
JOINT_ALL = P45_ALL + P46_ALL  # 262 tokens (k=65/66 primary)

# CM_CFCE_0020_1739 Num 407 (pp. 23-24, 5 Mar 1924, Frontera -> yuco; 00..99, 122 clean tokens)
NO407_SEGS = [
    [2,48,68,14,3,42,66,84,80,20,52],
    [85,38,47,68,60,15,74,34,9,38],
    [80,13,27,4,97,42,70,17,3,38,81,60,37,84,15,48,52,8,99,34],
    [5,48,69,37,94,18,26,47,94,12,1,51,60,37,4,91,11,64,2,38],
    [47,82,64,56,3,70,17,80,5,34,84,45,33,10,81,26,51,80,13,34,29],
    [64,32,80,13,3,70,11,84,26,38,52,19,38,8,0,34,13,83,14,87,56],
    [24,80,77,4,51,88,5,42,36,80,37,94,14,49,60,17,80,2,88],
]
NO407_ALL = [x for s in NO407_SEGS for x in s]

# Embedded Spanish unigram % and 26x26 bigram log-prob table (x100, es-gutenberg 4,922,245 chars)
ES_UNI_PCT = [12.232, 1.557, 3.632, 4.871, 13.336, 0.83, 1.211, 1.771, 6.001, 0.517, 0.101, 5.31, 2.806, 6.829, 9.341, 2.292, 1.429, 6.317, 7.147, 4.744, 4.451, 1.086, 0.276, 0.088, 1.457, 0.368]
ES_FREQ = [x / sum(ES_UNI_PCT) for x in ES_UNI_PCT]
ES_BG_X100 = [
    [-383, -292, -282, -239, -350, -460, -424, -444, -434, -499, -649, -233, -298, -207, -525, -337, -362, -230, -203, -319, -426, -394, -679, -679, -357, -499],
    [-125, -641, -818, -797, -198, -911, -1084, -911, -178, -582, -1194, -248, -851, -851, -270, -872, -999, -183, -470, -594, -269, -900, -880, -1194, -467, -1194],
    [-170, -957, -502, -878, -219, -636, -1039, -233, -179, -1169, -547, -416, -868, -898, -129, -823, -799, -344, -819, -398, -245, -1118, -995, -1279, -744, -1118],
    [-199, -531, -545, -468, -100, -554, -614, -519, -202, -728, -758, -532, -494, -549, -146, -544, -554, -391, -462, -426, -396, -602, -555, -1088, -514, -1147],
    [-318, -459, -301, -287, -332, -466, -403, -406, -440, -469, -788, -214, -333, -182, -459, -362, -436, -205, -184, -344, -487, -395, -556, -539, -429, -494],
    [-202, -550, -441, -531, -208, -384, -556, -450, -184, -720, -760, -341, -454, -487, -198, -490, -750, -236, -435, -286, -193, -624, -515, -1021, -485, -937],
    [-163, -603, -580, -607, -242, -579, -577, -335, -284, -847, -949, -387, -520, -382, -165, -593, -819, -208, -505, -407, -157, -788, -577, -974, -604, -929],
    [-109, -516, -586, -616, -133, -627, -681, -576, -211, -851, -924, -601, -564, -580, -174, -630, -721, -476, -536, -385, -341, -731, -589, -1207, -544, -1097],
    [-211, -411, -288, -272, -204, -466, -341, -562, -603, -365, -677, -311, -320, -204, -241, -458, -519, -300, -255, -295, -588, -415, -705, -756, -588, -467],
    [-139, -974, -827, -800, -184, -789, -1084, -889, -396, -864, -1084, -864, -923, -889, -82, -889, -923, -800, -779, -889, -206, -889, -974, -1084, -813, -1084],
    [-303, -428, -431, -474, -112, -270, -503, -392, -208, -664, -681, -369, -474, -228, -320, -461, -664, -455, -302, -326, -327, -637, -388, -920, -389, -920],
    [-127, -481, -354, -355, -189, -482, -404, -518, -279, -634, -706, -228, -381, -540, -192, -391, -504, -481, -407, -366, -389, -409, -672, -961, -433, -635],
    [-140, -310, -641, -693, -156, -656, -738, -628, -187, -849, -916, -702, -537, -617, -180, -270, -824, -665, -532, -534, -257, -793, -656, -1092, -479, -1092],
    [-219, -497, -273, -205, -242, -430, -336, -484, -304, -588, -602, -341, -411, -500, -199, -402, -384, -483, -311, -185, -405, -445, -604, -876, -470, -499],
    [-332, -398, -311, -269, -314, -394, -497, -422, -485, -517, -677, -287, -277, -195, -471, -337, -339, -226, -178, -313, -373, -438, -505, -743, -346, -567],
    [-150, -786, -626, -747, -176, -703, -809, -608, -271, -993, -962, -315, -762, -801, -141, -487, -889, -208, -545, -463, -234, -889, -748, -1038, -707, -1038],
    [-1076, -1185, -1185, -991, -1076, -1185, -1185, -1185, -1185, -1185, -1185, -1185, -1076, -1185, -1185, -1185, -966, -1185, -1076, -1185, 0, -1185, -1185, -1185, -1185, -1185],
    [-151, -484, -363, -318, -165, -541, -463, -518, -236, -692, -683, -352, -351, -406, -208, -441, -401, -350, -344, -286, -406, -483, -631, -1063, -448, -576],
    [-220, -483, -297, -296, -184, -474, -507, -383, -249, -635, -675, -370, -354, -433, -269, -288, -361, -477, -348, -198, -282, -458, -563, -966, -363, -785],
    [-156, -599, -550, -612, -160, -599, -698, -244, -227, -871, -792, -511, -579, -594, -166, -608, -809, -228, -481, -430, -310, -768, -514, -1049, -508, -824],
    [-289, -415, -340, -366, -94, -580, -451, -563, -265, -476, -799, -353, -388, -203, -594, -405, -576, -288, -273, -382, -804, -472, -684, -830, -403, -539],
    [-185, -887, -782, -536, -96, -963, -938, -963, -127, -938, -1048, -761, -828, -875, -209, -792, -808, -652, -769, -808, -309, -808, -963, -1158, -738, -1158],
    [-171, -554, -493, -504, -184, -579, -607, -169, -159, -781, -727, -450, -465, -293, -227, -509, -750, -428, -418, -396, -617, -660, -492, -911, -534, -911],
    [-268, -668, -185, -507, -364, -637, -907, -442, -128, -907, -798, -490, -546, -688, -446, -159, -527, -668, -546, -177, -603, -431, -798, -393, -564, -798],
    [-191, -392, -285, -271, -227, -410, -458, -387, -440, -573, -753, -286, -311, -357, -190, -307, -351, -412, -269, -305, -419, -399, -483, -948, -450, -783],
    [-81, -436, -312, -354, -338, -530, -436, -507, -519, -665, -940, -435, -438, -453, -135, -436, -363, -552, -444, -487, -398, -546, -745, -889, -377, -657]
]
ALPH = "abcdefghijklmnopqrstuvwxyz"
C2I = {c: i for i, c in enumerate(ALPH)}
LETTERS25 = [c for c in ALPH if c != "w"]
SYLLS24 = ["de","la","el","en","es","se","co","pa","ra","ta","to","do","no","al","ci","on","ca","re","te","lo","su","me","ar","er"]
COL_UNITS = LETTERS25 + SYLLS24
COL_UNIT_IDS = [[C2I[ch] for ch in u] for u in COL_UNITS]
COL_UNIT_LENS = [len(u) for u in COL_UNITS]


def ic(seq) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def cross_ic(a: list[int], b: list[int]) -> float:
    ca, cb = Counter(a), Counter(b)
    return sum(ca[k] * cb[k] for k in ca) / (len(a) * len(b))


def pearson_r(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def corr_d1(segs: list[list[int]]) -> float:
    xs = [a // 10 for s in segs for a, b in zip(s, s[1:])]
    ys = [b // 10 for s in segs for a, b in zip(s, s[1:])]
    return pearson_r(xs, ys)


def mean_sd(vals: list[float]) -> tuple[float, float]:
    m = sum(vals) / len(vals)
    sd = math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals))
    return m, sd


def bigram_score(pt_segs: list[list[int]]) -> float:
    tot = 0
    cnt = 0
    for s in pt_segs:
        for i in range(len(s) - 1):
            tot += ES_BG_X100[s[i]][s[i + 1]]
            cnt += 1
    return (tot / (100.0 * cnt)) if cnt else -99.0


def repeated_bigrams(segs: list[list[int]]) -> list[tuple[str, int]]:
    bg = Counter((a, b) for s in segs for a, b in zip(s, s[1:]))
    return sorted((f"{a:02d}.{b:02d}", v) for (a, b), v in bg.items() if v >= 2)


def max_run_le(seq: list[int], thresh: int = 49) -> tuple[int, int, int]:
    best = (0, 0, 0)
    cur = 0
    start = 0
    for idx, x in enumerate(seq):
        if x <= thresh:
            if cur == 0:
                start = idx
            cur += 1
            if cur > best[0]:
                best = (cur, start, idx)
        else:
            cur = 0
    return best


def sa_twohalf_bigram(ct_segs: list[list[int]], seed: int, restarts: int = 2, steps: int = 1200) -> float:
    rng = random.Random(seed)
    best = -99.0
    for _ in range(restarts):
        a1 = [rng.randrange(26) for _ in range(49)]
        a2 = [rng.randrange(26) for _ in range(49)]
        cur = bigram_score([[a1[c - 1] if c <= 49 else a2[c - 50] for c in s] for s in ct_segs])
        for st in range(steps):
            t = 0.25 * ((0.015 / 0.25) ** (st / steps))
            if rng.random() < 0.5:
                i = rng.randrange(49)
                old = a1[i]
                nv = rng.randrange(26)
                if nv == old:
                    continue
                a1[i] = nv
                sc = bigram_score([[a1[c - 1] if c <= 49 else a2[c - 50] for c in s] for s in ct_segs])
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    a1[i] = old
            else:
                i = rng.randrange(49)
                old = a2[i]
                nv = rng.randrange(26)
                if nv == old:
                    continue
                a2[i] = nv
                sc = bigram_score([[a1[c - 1] if c <= 49 else a2[c - 50] for c in s] for s in ct_segs])
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    a2[i] = old
    return best


def sa_flex98_bigram(ct_segs: list[list[int]], seed: int, restarts: int = 3, steps: int = 1200) -> float:
    rng = random.Random(seed)
    best = -99.0
    for _ in range(restarts):
        ol = list(range(26))
        rng.shuffle(ol)
        raw = [ES_FREQ[l] * 98.0 for l in ol]
        al = [max(1, int(round(x))) for x in raw]
        while sum(al) > 98:
            idx = max(range(26), key=lambda i: al[i] - raw[i] if al[i] > 1 else -99.0)
            al[idx] -= 1
        while sum(al) < 98:
            idx = max(range(26), key=lambda i: raw[i] - al[i])
            al[idx] += 1
        def mk(o, a):
            mp: dict[int, int] = {}
            pos = 1
            for l, k in zip(o, a):
                for c in range(pos, pos + k):
                    mp[c] = l
                pos += k
            return mp
        mp = mk(ol, al)
        cur = bigram_score([[mp[c] for c in s] for s in ct_segs])
        for st in range(steps):
            t = 0.25 * ((0.01 / 0.25) ** (st / steps))
            if rng.random() < 0.65:
                i, j = rng.sample(range(26), 2)
                ol[i], ol[j] = ol[j], ol[i]
                al[i], al[j] = al[j], al[i]
                mp2 = mk(ol, al)
                sc = bigram_score([[mp2[c] for c in s] for s in ct_segs])
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    ol[i], ol[j] = ol[j], ol[i]
                    al[i], al[j] = al[j], al[i]
            else:
                i, j = rng.sample(range(26), 2)
                if al[i] <= 1:
                    continue
                al[i] -= 1
                al[j] += 1
                mp2 = mk(ol, al)
                sc = bigram_score([[mp2[c] for c in s] for s in ct_segs])
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    al[i] += 1
                    al[j] -= 1
    return best


def sa_unconstrained_bigram(ct_segs: list[list[int]], seed: int, restarts: int = 2, steps: int = 1600) -> float:
    rng = random.Random(seed)
    uniq = sorted(set(x for s in ct_segs for x in s))
    c2u = {c: i for i, c in enumerate(uniq)}
    cu = [[c2u[c] for c in s] for s in ct_segs]
    v = len(uniq)
    best = -99.0
    for _ in range(restarts):
        cm = [rng.randrange(26) for _ in range(v)]
        cur = bigram_score([[cm[x] for x in s] for s in cu])
        for st in range(steps):
            t = 0.25 * ((0.015 / 0.25) ** (st / steps))
            i = rng.randrange(v)
            old = cm[i]
            nv = rng.randrange(26)
            if nv == old:
                continue
            cm[i] = nv
            sc = bigram_score([[cm[x] for x in s] for s in cu])
            if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                cur = sc
                if sc > best: best = sc
            else:
                cm[i] = old
    return best


def sa_twocol_mixed_bigram(ct_segs: list[list[int]], seed: int, restarts: int = 2, steps: int = 1200) -> float:
    rng = random.Random(seed)
    nt = sum(len(s) for s in ct_segs)
    best = -99.0
    for _ in range(restarts):
        p1 = list(range(49)); rng.shuffle(p1)
        p2 = list(range(49)); rng.shuffle(p2)
        def eval_p(a1, a2):
            tot_len = 0
            pts = []
            for s in ct_segs:
                row = []
                for c in s:
                    u = a1[c - 1] if c <= 49 else a2[c - 50]
                    row.extend(COL_UNIT_IDS[u])
                    tot_len += COL_UNIT_LENS[u]
                pts.append(row)
            ratio = tot_len / nt
            pen = 0.0
            if ratio < 1.20: pen = 5.0 * (1.20 - ratio)
            elif ratio > 1.55: pen = 5.0 * (ratio - 1.55)
            return bigram_score(pts) - pen
        cur = eval_p(p1, p2)
        for st in range(steps):
            t = 0.30 * ((0.015 / 0.30) ** (st / steps))
            if rng.random() < 0.5:
                i, j = rng.sample(range(49), 2)
                p1[i], p1[j] = p1[j], p1[i]
                sc = eval_p(p1, p2)
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    p1[i], p1[j] = p1[j], p1[i]
            else:
                i, j = rng.sample(range(49), 2)
                p2[i], p2[j] = p2[j], p2[i]
                sc = eval_p(p1, p2)
                if sc >= cur or rng.random() < math.exp((sc - cur) / t):
                    cur = sc
                    if sc > best: best = sc
                else:
                    p2[i], p2[j] = p2[j], p2[i]
    return best


def all_pair_partitions() -> list[list[tuple[int, int]]]:
    out: list[list[tuple[int, int]]] = []
    def rec(rem: list[int], acc: list[tuple[int, int]]) -> None:
        if not rem:
            out.append(list(acc))
            return
        first = rem[0]
        for i in range(1, len(rem)):
            acc.append((first, rem[i]))
            rec(rem[1:i] + rem[i + 1:], acc)
            acc.pop()
    rec(list(range(10)), [])
    return out


def decode_no407_btxz() -> list[str]:
    sh = [1, 19, 23, 25]
    out = []
    for s in NO407_SEGS:
        row = []
        for c in s:
            cc = 100 if c == 0 else c
            r = (cc - 1) // 26
            o = (cc - 1) % 26
            row.append(ALPH[(o + sh[r]) % 26])
        out.append("".join(row))
    return out


def crib_compat_windows(segs: list[list[int]], crib: str) -> int:
    m = len(crib)
    hits = 0
    for s in segs:
        for i in range(len(s) - m + 1):
            sub = s[i:i + m]
            if all(crib[a] == crib[b] for a in range(m) for b in range(a + 1, m) if sub[a] == sub[b]):
                hits += 1
    return hits


def exact_boundary_clash(toks: list[int], crib: str) -> bool:
    return any(crib[a] != crib[b] for a in range(len(toks)) for b in range(a + 1, len(toks)) if toks[a] == toks[b])


def compute_core() -> dict:
    n = len(P45_ALL)
    cnt = Counter(P45_ALL)
    v = len(cnt)
    bgs = [bg for s in P45_SEGS for bg in zip(s, s[1:])]
    raw_digits = "".join(f"{x:02d}" for x in P45_ALL)
    odd_pairs = [int(raw_digits[i:i + 2]) for i in range(1, len(raw_digits) - 1, 2)]
    d1_counts = [sum(1 for x in P45_ALL if x // 10 == d) for d in range(10)]
    d2_counts = [sum(1 for x in P45_ALL if x % 10 == d) for d in range(10)]
    grid = [[cnt.get(10 * i + j, 0) for j in range(10)] for i in range(10)]

    exp_cell = n / 98.0
    gof_97 = sum((cnt.get(k, 0) - exp_cell) ** 2 / exp_cell for k in range(1, 99))

    xs_d1 = [a // 10 for s in P45_SEGS for a, b in zip(s, s[1:])]
    ys_d1 = [b // 10 for s in P45_SEGS for a, b in zip(s, s[1:])]
    xs_d2 = [a % 10 for s in P45_SEGS for a, b in zip(s, s[1:])]
    ys_d2 = [b % 10 for s in P45_SEGS for a, b in zip(s, s[1:])]
    xs_c = [a for s in P45_SEGS for a, b in zip(s, s[1:])]
    ys_c = [b for s in P45_SEGS for a, b in zip(s, s[1:])]
    xs_no139x = [a // 10 for s in P45_SEGS for a, b in zip(s, s[1:]) if not (a == 13 and b in (96, 97, 98))]
    ys_no139x = [b // 10 for s in P45_SEGS for a, b in zip(s, s[1:]) if not (a == 13 and b in (96, 97, 98))]
    xs_no19 = [a // 10 for s in P45_SEGS for a, b in zip(s, s[1:]) if (a // 10) not in (1, 9) and (b // 10) not in (1, 9)]
    ys_no19 = [b // 10 for s in P45_SEGS for a, b in zip(s, s[1:]) if (a // 10) not in (1, 9) and (b // 10) not in (1, 9)]

    rng = random.Random(42)
    unif_ics, unif_vs, unif_gofs = [], [], []
    for _ in range(2000):
        sim = [rng.randint(1, 98) for _ in range(n)]
        unif_ics.append(ic(sim))
        sc = Counter(sim)
        unif_vs.append(len(sc))
        unif_gofs.append(sum((sc.get(k, 0) - exp_cell) ** 2 / exp_cell for k in range(1, 99)))
    uic_m, uic_sd = mean_sd(unif_ics)
    uv_m, uv_sd = mean_sd([float(x) for x in unif_vs])
    ug_m, ug_sd = mean_sd(unif_gofs)
    ic1 = ic(P45_ALL)
    p_ic_unif = sum(1 for x in unif_ics if x >= ic1) / len(unif_ics)
    p_gof_unif = sum(1 for x in unif_gofs if x >= gof_97) / len(unif_gofs)

    rng_sh = random.Random(43)
    sh_corrs = []
    for _ in range(2000):
        arr = list(P45_ALL)
        rng_sh.shuffle(arr)
        sh_corrs.append(corr_d1([arr[:77], arr[77:130], arr[130:]]))
    r_d1 = pearson_r(xs_d1, ys_d1)
    p_corr_d1 = sum(1 for x in sh_corrs if abs(x) >= abs(r_d1)) / len(sh_corrs)

    succs_13 = sorted(b for s in P45_SEGS for a, b in zip(s, s[1:]) if a == 13)
    rng_13 = random.Random(44)
    hits_span3 = 0
    for _ in range(2000):
        arr = list(P45_ALL)
        rng_13.shuffle(arr)
        sc_map: dict[int, list[int]] = {}
        for s in (arr[:77], arr[77:130], arr[130:]):
            for a, b in zip(s, s[1:]):
                sc_map.setdefault(a, []).append(b)
        if any(len(ss) >= 6 and max(sum(1 for y in ss if (y - x) % 100 <= 2) for x in ss) >= 5 for ss in sc_map.values()):
            hits_span3 += 1

    # Straddling checkerboard best over 45 escape pairs
    d_segs = ["".join(f"{c:02d}" for c in s) for s in P45_SEGS]
    sc_best = (0.0, 0, 0, 0, 0)
    for e1, e2 in combinations(range(10), 2):
        es = {str(e1), str(e2)}
        toks = []
        for ds in d_segs:
            i = 0
            while i < len(ds):
                if ds[i] in es and i + 1 < len(ds):
                    toks.append(ds[i:i + 2]); i += 2
                else:
                    toks.append(ds[i]); i += 1
        val = ic(toks)
        if val > sc_best[0]:
            sc_best = (val, e1, e2, len(toks), len(set(toks)))

    # Cleaned p. 46 (catalogue 11465) primary k=65/66 vs secondary k=104
    run_len, run_lo, run_hi = max_run_le(P46_P1_K65, 49)
    run_len_104, _, _ = max_run_le(P46_P1_K104, 49)
    obs_cross_k65 = cross_ic(P45_ALL, P46_ALL)
    p46_k104_all = P46_P1_K104 + P46_P2_DEDUP
    joint_k104_all = P45_ALL + p46_k104_all
    rep_bg_k65 = repeated_bigrams(JOINT_SEGS)
    rep_bg_k104 = repeated_bigrams(P45_SEGS + [P46_P1_PRE_104, P46_P1_POST_104, P46_P2_DEDUP])

    # Run >= 38 in <= 49 significance (5000 draws)
    rng_run = random.Random(42)
    hits_unif = hits_emp = 0
    for _ in range(5000):
        su = [rng_run.randint(1, 98) for _ in range(74)]
        if max_run_le(su, 49)[0] >= 38:
            hits_unif += 1
        se = list(P46_ALL); rng_run.shuffle(se)
        if max_run_le(se, 49)[0] >= 38:
            hits_emp += 1

    # Self-repeats & Half-1/Half-2 splits on JOINT k=65/66 (257 adjacent pairs)
    joint_adj = sum(len(s) - 1 for s in JOINT_SEGS)
    joint_sr = sum(1 for s in JOINT_SEGS for a, b in zip(s, s[1:]) if a == b)
    joint_ic = ic(JOINT_ALL)
    h1 = [x for x in JOINT_ALL if 1 <= x <= 49]
    h2 = [x for x in JOINT_ALL if 50 <= x <= 98]

    # 1739 Num 407 BTXZ check (08 == 'i' verified in deposita)
    no407_dec = decode_no407_btxz()
    no407_flat = [ord(ch) - 97 for s in no407_dec for ch in s]
    btxz_code08 = ALPH[((8 - 1) % 26 + 1) % 26]
    btxz_code66 = ALPH[((66 - 1) % 26 + 23) % 26]
    btxz_code10 = ALPH[((10 - 1) % 26 + 1) % 26]

    # Exact boundary crib repeat-clash audit
    p45_post_ac = P45_SEG2[:6]
    p45_pre_yh = P45_SEG2[-6:]
    p46_pre_aq = P46_P2_DEDUP[-9:]
    ac_res = {cr: ("clash" if exact_boundary_clash(p45_post_ac[:len(cr)], cr) else "ok") for cr in ["queel", "queno", "quees", "queya", "quesu", "quese"]}
    yh_res = {cr: ("clash" if exact_boundary_clash(p45_pre_yh[-len(cr):], cr) else "ok") for cr in ["alque", "loque", "elque", "porque"]}
    aq_res = {cr: ("clash" if exact_boundary_clash(p46_pre_aq[-len(cr):], cr) else "ok") for cr in ["lodemas", "efectos", "losfines"]}

    return {
        "target": "delahuerta1924no20",
        "catalogue_id": "11464",
        "tokens": n,
        "segments": [len(s) for s in P45_SEGS],
        "distinct": v,
        "ic_unigram": round(ic1, 5),
        "ic_bigram": round(ic(bgs), 5),
        "ic_shifted_by_1_digit": round(ic(odd_pairs), 5),
        "distinct_shifted_by_1_digit": len(set(odd_pairs)),
        "uniform_1_98_ic_mean": round(uic_m, 5),
        "uniform_1_98_ic_sd": round(uic_sd, 5),
        "uniform_1_98_ic_p": round(p_ic_unif, 4),
        "uniform_1_98_v_mean": round(uv_m, 2),
        "uniform_1_98_v_sd": round(uv_sd, 2),
        "gof_chi2_97": round(gof_97, 2),
        "uniform_gof_mean": round(ug_m, 2),
        "uniform_gof_p": round(p_gof_unif, 4),
        "d1_counts": d1_counts,
        "d2_counts": d2_counts,
        "grid_10x10": grid,
        "corr_c_lag1": round(pearson_r(xs_c, ys_c), 4),
        "corr_d1_lag1": round(r_d1, 4),
        "corr_d2_lag1": round(pearson_r(xs_d2, ys_d2), 4),
        "corr_d1_lag1_p_two": round(p_corr_d1, 4),
        "corr_d1_excl_13_96_98": round(pearson_r(xs_no139x, ys_no139x), 4),
        "corr_d1_excl_tens_1_9": round(pearson_r(xs_no19, ys_no19), 4),
        "code_13_successors": succs_13,
        "code_13_span3_null_p": round(hits_span3 / 2000.0, 4),
        "straddling_checkerboard_best": {
            "pair": [sc_best[1], sc_best[2]],
            "ic": round(sc_best[0], 5),
            "tokens": sc_best[3],
            "distinct": sc_best[4],
        },
        "sibling_p46_clean_11465": {
            "part1_digits": 149,
            "part2_raw_digits": 67,
            "part2_dedup_digits": 62,
            "line4_group4": "92607",
            "ditto_part2_removed": "08572",
            "ditto_l3_l4_removed": "55314 (one 5 at k=65/66)",
            "primary_split_k": 65,
            "segments": [len(s) for s in P46_SEGS],
            "tokens": len(P46_ALL),
            "distinct": len(set(P46_ALL)),
            "p1_ic": round(ic(P46_P1_K65), 5),
            "p1_corr_d1": round(corr_d1([P46_P1_K65]), 4),
            "p2_dedup_corr_d1": round(corr_d1([P46_P2_DEDUP]), 4),
            "ic": round(ic(P46_ALL), 5),
            "cross_ic_p45_vs_p1": round(cross_ic(P45_ALL, P46_P1_K65), 5),
            "cross_ic_p1_vs_p2": round(cross_ic(P46_P1_K65, P46_P2_DEDUP), 5),
            "clean_cross_ic_p45": round(obs_cross_k65, 5),
            "opening_45_le49": sum(1 for x in P46_P1_K65[:45] if x <= 49),
            "half1_max_run_le49": run_len,
            "half1_run_span": [run_lo, run_hi],
            "half1_run38_unif_p": round(hits_unif / 5000.0, 5),
            "half1_run38_emp_p": round(hits_emp / 5000.0, 5),
            "secondary_k104_comparison": {
                "split_k": 104,
                "p1_ic": round(ic(P46_P1_K104), 5),
                "joint_ic": round(ic(joint_k104_all), 5),
                "cross_ic_p45_vs_p1": round(cross_ic(P45_ALL, P46_P1_K104), 5),
                "cross_ic_p1_vs_p2": round(cross_ic(P46_P1_K104, P46_P2_DEDUP), 5),
                "half1_max_run_le49": run_len_104,
                "n_rep_bigrams": len(rep_bg_k104),
            },
        },
        "joint_45_46": {
            "tokens": len(JOINT_ALL),
            "distinct": len(set(JOINT_ALL)),
            "ic": round(joint_ic, 5),
            "corr_d1": round(corr_d1(JOINT_SEGS), 4),
            "self_repeats": joint_sr,
            "adjacent_pairs": joint_adj,
            "self_repeat_p0": round((1.0 - joint_ic) ** joint_adj, 4),
            "missing_count_00_99": 100 - len(set(JOINT_ALL)),
            "low_frac_45": round(sum(1 for x in P45_ALL if x <= 49) / len(P45_ALL), 3),
            "low_frac_46": round(sum(1 for x in P46_ALL if x <= 49) / len(P46_ALL), 3),
            "half1_n": len(h1),
            "half1_v": len(set(h1)),
            "half1_ic": round(ic(h1), 5),
            "half2_n": len(h2),
            "half2_v": len(set(h2)),
            "half2_ic": round(ic(h2), 5),
            "n_rep_bigrams": len(rep_bg_k65),
            "rep_bigrams": rep_bg_k65,
        },
        "sibling_1739_no407": {
            "tokens": len(NO407_ALL),
            "distinct": len(set(NO407_ALL)),
            "raw_ic": round(ic(NO407_ALL), 5),
            "corr_d1": round(corr_d1(NO407_SEGS), 4),
            "btxz_collapsed_ic": round(ic(no407_flat), 5),
            "btxz_code_08": btxz_code08,
            "btxz_code_66": btxz_code66,
            "btxz_code_10": btxz_code10,
            "btxz_sample_seg3": no407_dec[2],
            "btxz_sample_seg4": no407_dec[3],
            "cross_ic_with_p45": round(cross_ic(P45_ALL, NO407_ALL), 5),
        },
        "boundary_crib_repeats": {
            "p45_post_aunque_creo_6": [f"{x:02d}" for x in p45_post_ac],
            "p45_pre_ya_ha_salido_6": [f"{x:02d}" for x in p45_pre_yh],
            "p46_pre_a_que_haya_lugar_9": [f"{x:02d}" for x in p46_pre_aq],
            "aunque_creo_clashes": ac_res,
            "ya_ha_salido_clashes": yh_res,
            "a_que_haya_lugar_clashes": aq_res,
        },
    }


def max_4row_ic_modm(flat: list[int], cuts: tuple[int, int, int], M: int) -> float:
    hists = [[0] * M for _ in range(4)]
    for x in flat:
        if x <= cuts[0]: r, base = 0, 1
        elif x <= cuts[1]: r, base = 1, cuts[0] + 1
        elif x <= cuts[2]: r, base = 2, cuts[1] + 1
        else: r, base = 3, cuts[2] + 1
        hists[r][(x - base) % M] += 1
    denom = float(len(flat) * (len(flat) - 1))
    best = 0.0
    for d1 in range(M):
        h01 = [hists[0][i] + hists[1][(i + d1) % M] for i in range(M)]
        for d2 in range(M):
            h012 = [h01[i] + hists[2][(i + d2) % M] for i in range(M)]
            for d3 in range(M):
                s_num = 0
                for i in range(M):
                    v = h012[i] + hists[3][(i + d3) % M]
                    s_num += v * (v - 1)
                val = s_num / denom
                if val > best:
                    best = val
    return best


def compute_full_controls() -> dict:
    rng = random.Random(11464)
    n_ctrl = 20

    # MODEL A: exact mod-M 4-row keyword-offset collapse check on JOINT (k=65) + Num 407 positive control
    model_a_rows = []
    for lbl, cuts, M in [
        ("[24,48,72] M=24", (24, 48, 72), 24),
        ("[25,50,75] M=25", (25, 50, 75), 25),
        ("[26,52,78] M=26", (26, 52, 78), 26),
        ("[27,54,81] M=27", (27, 54, 81), 27),
    ]:
        val = max_4row_ic_modm(JOINT_ALL, cuts, M)
        model_a_rows.append({"label": lbl, "cuts": list(cuts), "M": M, "joint_max_ic": round(val, 5)})
    no407_a_ic = max_4row_ic_modm([100 if c == 0 else c for c in NO407_ALL], (26, 52, 78), 26)

    # MODEL B: Two-Half (01..49 / 50..98) 49 cyclic+rev half-folds, 945 5x10/10x5 pair folds, and SA (n=20)
    h1_hist = [0] * 49
    h2_hist = [0] * 49
    for x in JOINT_ALL:
        if x <= 49: h1_hist[x - 1] += 1
        else: h2_hist[x - 50] += 1
    denom = float(len(JOINT_ALL) * (len(JOINT_ALL) - 1))
    def half_fold_max(a: list[int], b: list[int]) -> tuple[float, float, float, float]:
        sbs = sum((a[i] + b[i]) * (a[i] + b[i] - 1) for i in range(49)) / denom
        rev0 = sum((a[i] + b[48 - i]) * (a[i] + b[48 - i] - 1) for i in range(49)) / denom
        bc = br = 0.0
        for sh in range(49):
            vc = sum((a[i] + b[(i + sh) % 49]) * (a[i] + b[(i + sh) % 49] - 1) for i in range(49)) / denom
            vr = sum((a[i] + b[(48 - i + sh) % 49]) * (a[i] + b[(48 - i + sh) % 49] - 1) for i in range(49)) / denom
            if vc > bc: bc = vc
            if vr > br: br = vr
        return sbs, rev0, bc, br
    hf_sbs, hf_rev0, hf_bc, hf_br = half_fold_max(h1_hist, h2_hist)
    hf_null = []
    for k in range(n_ctrl):
        perm = list(range(1, 99)); random.Random(30000 + k).shuffle(perm)
        a = [0] * 49; b = [0] * 49
        for x in JOINT_ALL:
            y = perm[x - 1]
            if y <= 49: a[y - 1] += 1
            else: b[y - 50] += 1
        hf_null.append(half_fold_max(a, b)[2])
    hf_nm, hf_nsd = mean_sd(hf_null)

    parts = all_pair_partitions()
    def best_pair_fold(seq: list[int], by_tens: bool) -> float:
        d1 = [x // 10 for x in seq]
        d2 = [x % 10 for x in seq]
        best = 0.0
        for pt in parts:
            rmap = [0] * 10
            for ri, (a, b) in enumerate(pt):
                rmap[a] = ri; rmap[b] = ri
            cnt = Counter((rmap[x] * 10 + y) if by_tens else (x * 10 + rmap[y]) for x, y in zip(d1, d2))
            v = sum(c * (c - 1) for c in cnt.values()) / denom
            if v > best: best = v
        return best
    t_best = best_pair_fold(JOINT_ALL, True)
    u_best = best_pair_fold(JOINT_ALL, False)

    # Model B3: Two-Half 26-letter SA equal-effort n=20
    b_real = sa_twohalf_bigram(JOINT_SEGS, 11464, 2, 1200)
    b_null = []
    for k in range(n_ctrl):
        arr = list(JOINT_ALL); rng.shuffle(arr)
        ns = [arr[:77], arr[77:130], arr[130:157], arr[157:231], arr[231:262]]
        b_null.append(sa_twohalf_bigram(ns, 32000 + k, 2, 1200))
    b_m, b_sd = mean_sd(b_null)

    # MODEL C1 (flexible 98-cell) equal-effort n=20 on JOINT (k=65)
    c1_real = sa_flex98_bigram(JOINT_SEGS, 11464, 3, 1200)
    c1_null = []
    for k in range(n_ctrl):
        arr = list(JOINT_ALL); rng.shuffle(arr)
        ns = [arr[:77], arr[77:130], arr[130:157], arr[157:231], arr[231:262]]
        c1_null.append(sa_flex98_bigram(ns, 20000 + k, 3, 1200))
    c1_m, c1_sd = mean_sd(c1_null)

    # MODEL C2 (unconstrained homophonic) equal-effort n=20 on JOINT (k=65)
    c2_real = sa_unconstrained_bigram(JOINT_SEGS, 11464, 2, 1600)
    c2_null = []
    for k in range(n_ctrl):
        arr = list(JOINT_ALL); rng.shuffle(arr)
        ns = [arr[:77], arr[77:130], arr[130:157], arr[157:231], arr[231:262]]
        c2_null.append(sa_unconstrained_bigram(ns, 40000 + k, 2, 1600))
    c2_m, c2_sd = mean_sd(c2_null)

    # MODEL D (periodic mod 98 on 01..98, JOINT k=65)
    seq0 = [c - 1 for c in JOINT_ALL]
    mod98_rows = []
    for p in [2, 3, 4, 5, 6, 8, 10, 12]:
        def best_per(seq: list[int], sd: int) -> float:
            rr = random.Random(sd); b = 0.0
            for _ in range(2):
                ks = [rr.randrange(98) for _ in range(p)]
                for _ in range(3):
                    for j in range(p):
                        base = Counter((seq[idx] - ks[idx % p]) % 98 for idx in range(len(seq)) if idx % p != j)
                        sub = [seq[idx] for idx in range(j, len(seq), p)]
                        bk, bs = ks[j], -1
                        for cand in range(98):
                            sc = Counter((x - cand) % 98 for x in sub)
                            val = sum(c * (c - 1) + 2 * c * base[u] for u, c in sc.items())
                            if val > bs: bs, bk = val, cand
                        ks[j] = bk
                b = max(b, ic([(seq[idx] - ks[idx % p]) % 98 for idx in range(len(seq))]))
            return b
        sh = list(seq0); random.Random(70000 + p).shuffle(sh)
        mod98_rows.append({"period": p, "real_ic": round(best_per(seq0, 60000 + p), 5), "null_ic": round(best_per(sh, 80000 + p), 5)})

    # MODEL E (constrained two-column 01..49/50..98 mixed 25 letters + 24 2-letter syllables, ratio cap 1.20..1.55, n=20)
    e_real = sa_twocol_mixed_bigram(JOINT_SEGS, 11464, 2, 1200)
    e_null = []
    for k in range(n_ctrl):
        arr = list(JOINT_ALL); rng.shuffle(arr)
        ns = [arr[:77], arr[77:130], arr[130:157], arr[157:231], arr[231:262]]
        e_null.append(sa_twocol_mixed_bigram(ns, 50000 + k, 2, 1200))
    e_m, e_sd = mean_sd(e_null)

    # MODEL F (pure-stdlib Realistic Half-1-Skewed 98-slot Planted Spanish Control, n_ctrl=10)
    # 5 exact segment lengths [77, 53, 27, 74, 31], 0/257 self-repeats, L<->H bias on p.45/S5, 96% Half-1 on p.46[:45].
    spanish_pool = (
        "parasuconocimientoparticipolequediafueronatacadosvillahermosayelpuebloporrebeldesquecomandangenerales"
        "habiendosidorechazadosbizarrameteporgeneralcumpliendoconnuestrodebereestuvimosenlalineadefuegoconel"
        "honromemanifestarlequeelelementocivilnohapodidocooperarcomoesdebidoconlosquemehaproporcionado"
        "tengoequipadosochentahombrescooperaranrestablecerelordensaludoloafectuosamente"
        "enteradosuyocifradohoypuedoasegurarledentrodiezdiasquedarapacificadaregionveracruzpuesrebelion"
        "norevistegravedadsuplicoleordenarlasfuerzasdemarchahaciaelpuertoconlosrecursosnecesarios"
    )
    def build_half_balanced_98(rr: random.Random) -> list[int]:
        raw = [ES_FREQ[i] * 98.0 for i in range(26)]
        cnts = [max(1, int(round(x))) for x in raw]
        while sum(cnts) > 98:
            idx = max(range(26), key=lambda i: cnts[i] - raw[i] if cnts[i] > 1 else -99.0)
            cnts[idx] -= 1
        while sum(cnts) < 98:
            idx = max(range(26), key=lambda i: raw[i] - cnts[i])
            cnts[idx] += 1
        lo, hi = [], []
        top12 = set(sorted(range(26), key=lambda i: -ES_FREQ[i])[:12])
        for i in range(26):
            if i in top12 and cnts[i] >= 2:
                lo.append(i); hi.append(i)
                rem = cnts[i] - 2
                for _ in range(rem):
                    (lo if len(lo) <= len(hi) else hi).append(i)
            else:
                for _ in range(cnts[i]):
                    (lo if len(lo) <= len(hi) else hi).append(i)
        while len(lo) > 49: hi.append(lo.pop())
        while len(hi) > 49: lo.append(hi.pop())
        rr.shuffle(lo); rr.shuffle(hi)
        return lo + hi

    def sa_hb98_fast(ct_segs: list[list[int]], seed: int, restarts: int = 3, steps: int = 2400) -> tuple[float, list[int]]:
        rr = random.Random(seed)
        top12 = {i for i in sorted(range(26), key=lambda i: -ES_FREQ[i])[:12]}
        base_tmpl = build_half_balanced_98(random.Random(101))
        # Precompute bigram edges touching each code 0..97 for fast incremental delta
        edges_in: list[list[tuple[int, int, int]]] = [[] for _ in range(98)]
        flat_edges: list[tuple[int, int]] = []
        for s in ct_segs:
            for a, b in zip(s, s[1:]):
                ei = len(flat_edges)
                flat_edges.append((a - 1, b - 1))
                edges_in[a - 1].append((ei, a - 1, b - 1))
                if b != a:
                    edges_in[b - 1].append((ei, a - 1, b - 1))
        ne = len(flat_edges)
        inv_ne = 1.0 / (100.0 * ne)
        best_sc = -99.0
        best_k = list(base_tmpl)
        for _ in range(restarts):
            k = build_half_balanced_98(rr)
            hcnt = [[0] * 26, [0] * 26]
            for i, l in enumerate(k): hcnt[0 if i < 49 else 1][l] += 1
            esum = sum(ES_BG_X100[k[a]][k[b]] for a, b in flat_edges)
            cur = esum * inv_ne
            for st in range(steps):
                t = 0.25 * ((0.012 / 0.25) ** (st / steps))
                u = rr.randrange(98); v = rr.randrange(98)
                if u == v or k[u] == k[v]: continue
                ku, kv = k[u], k[v]
                hu, hv = (0 if u < 49 else 1), (0 if v < 49 else 1)
                if hu != hv:
                    if (ku in top12 and hcnt[hu][ku] <= 1) or (kv in top12 and hcnt[hv][kv] <= 1):
                        continue
                affected = {ei: (a, b) for ei, a, b in edges_in[u]}
                for ei, a, b in edges_in[v]: affected[ei] = (a, b)
                old_s = sum(ES_BG_X100[k[a]][k[b]] for a, b in affected.values())
                k[u], k[v] = kv, ku
                new_s = sum(ES_BG_X100[k[a]][k[b]] for a, b in affected.values())
                nesum = esum + (new_s - old_s)
                nsc = nesum * inv_ne
                if nsc >= cur or rr.random() < math.exp((nsc - cur) / t):
                    esum = nesum; cur = nsc
                    if hu != hv:
                        hcnt[hu][ku] -= 1; hcnt[hu][kv] += 1
                        hcnt[hv][kv] -= 1; hcnt[hv][ku] += 1
                    if nsc > best_sc:
                        best_sc = nsc; best_k = list(k)
                else:
                    k[u], k[v] = ku, kv
        return best_sc, best_k

    def make_plant(rr: random.Random) -> tuple[list[list[int]], str]:
        spans = []
        for L in [77, 53, 27, 74, 31]:
            st = rr.randrange(0, len(spanish_pool) - L - 1)
            spans.append(spanish_pool[st:st + L])
        kt = build_half_balanced_98(rr)
        inv_lo: dict[int, list[int]] = {}; inv_hi: dict[int, list[int]] = {}; inv_all: dict[int, list[int]] = {}
        for i, l in enumerate(kt):
            c = i + 1
            inv_all.setdefault(l, []).append(c)
            (inv_lo if c <= 49 else inv_hi).setdefault(l, []).append(c)
        psegs = []
        for si, sp in enumerate(spans):
            row = []; prev = -1
            for pos, ch in enumerate(sp):
                ci = C2I[ch]
                lp = [c for c in inv_lo.get(ci, []) if c != prev]
                hp = [c for c in inv_hi.get(ci, []) if c != prev]
                ap = [c for c in inv_all.get(ci, []) if c != prev] or inv_all[ci]
                if si == 3 and pos < 45 and lp and rr.random() < 0.96:
                    c = rr.choice(lp)
                elif si in (0, 1, 2, 4) and prev > 0:
                    pref = hp if prev <= 49 else lp
                    c = rr.choice(pref) if (pref and rr.random() < 0.68) else rr.choice(ap)
                else:
                    c = rr.choice(ap)
                row.append(c); prev = c
            psegs.append(row)
        return psegs, "".join(spans)

    f_n = 10
    f_real, _ = sa_hb98_fast(JOINT_SEGS, 91464, 3, 2400)
    f_nulls = []
    for k in range(f_n):
        rr_n = random.Random(92000 + k)
        ns = []
        for seg in JOINT_SEGS:
            a = list(seg)
            for _ in range(20):
                rr_n.shuffle(a)
                if all(x != y for x, y in zip(a, a[1:])): break
            ns.append(a)
        f_nulls.append(sa_hb98_fast(ns, 93000 + k, 3, 2400)[0])
    f_nm, f_nsd = mean_sd(f_nulls)
    f_paccs, f_pscs = [], []
    for k in range(f_n):
        psegs, ptxt = make_plant(random.Random(94000 + k))
        psc, pk = sa_hb98_fast(psegs, 95000 + k, 3, 2400)
        dec = "".join(ALPH[pk[c - 1]] for s in psegs for c in s)
        f_paccs.append(sum(a == b for a, b in zip(dec, ptxt)) / len(ptxt))
        f_pscs.append(psc)
    f_pm, f_psd = mean_sd(f_pscs)
    f_am, f_asd = mean_sd(f_paccs)

    return {
        "n_ctrl": n_ctrl,
        "scorer": "embedded Spanish 26x26 bigram log-prob (es-gutenberg, 4,922,245 chars)",
        "model_a_m3_4row_modm": {
            "rows": model_a_rows,
            "no407_m26_max_ic": round(no407_a_ic, 5),
        },
        "model_b_twohalf": {
            "half_fold_c_plus_49": round(hf_sbs, 5),
            "half_fold_99_minus_c": round(hf_rev0, 5),
            "half_fold_best_cyclic": round(hf_bc, 5),
            "half_fold_best_rev": round(hf_br, 5),
            "half_fold_null_mean": round(hf_nm, 5),
            "half_fold_null_sd": round(hf_nsd, 5),
            "pair_fold_5x10_tens_best_ic": round(t_best, 5),
            "pair_fold_10x5_units_best_ic": round(u_best, 5),
            "sa_2x1200_real": round(b_real, 4),
            "sa_2x1200_null_mean": round(b_m, 4),
            "sa_2x1200_null_sd": round(b_sd, 4),
            "sa_2x1200_z_vs_null": round((b_real - b_m) / b_sd, 2) if b_sd > 0 else 0.0,
        },
        "model_c1_flex98_joint": {
            "restarts": 3, "steps": 1200,
            "real": round(c1_real, 4),
            "null_mean": round(c1_m, 4),
            "null_sd": round(c1_sd, 4),
            "z_vs_null": round((c1_real - c1_m) / c1_sd, 2) if c1_sd > 0 else 0.0,
        },
        "model_c2_unconstrained_joint": {
            "restarts": 2, "steps": 1600,
            "real": round(c2_real, 4),
            "null_mean": round(c2_m, 4),
            "null_sd": round(c2_sd, 4),
            "z_vs_null": round((c2_real - c2_m) / c2_sd, 2) if c2_sd > 0 else 0.0,
        },
        "model_d_periodic_mod98_joint": mod98_rows,
        "model_e_twocol_mixed": {
            "restarts": 2, "steps": 1200,
            "ratio_cap": [1.20, 1.55],
            "real": round(e_real, 4),
            "null_mean": round(e_m, 4),
            "null_sd": round(e_sd, 4),
            "z_vs_null": round((e_real - e_m) / e_sd, 2) if e_sd > 0 else 0.0,
        },
        "model_f_realistic_half1_plant": {
            "n_ctrl": f_n, "restarts": 3, "steps": 2400,
            "real": round(f_real, 4),
            "null_mean": round(f_nm, 4),
            "null_sd": round(f_nsd, 4),
            "z_vs_null": round((f_real - f_nm) / f_nsd, 2) if f_nsd > 0 else 0.0,
            "plant_score_mean": round(f_pm, 4),
            "plant_score_sd": round(f_psd, 4),
            "plant_char_acc_mean": round(f_am, 4),
            "plant_char_acc_max": round(max(f_paccs), 4),
        },
    }



def _load_and_verify_p46_plaintext() -> None:
    """Cross-assert P46_P1_K65 and P46_P2_DEDUP against transcription_11465_p46.txt."""
    import pathlib, re
    p = pathlib.Path(__file__).resolve().parent / "transcription_11465_p46.txt"
    if not p.exists():
        return
    raw_lines = [ln for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    toks = [int(t) for ln in raw_lines for t in re.findall(r"\d{2}", ln)]
    if toks != P46_ALL:
        raise AssertionError(f"transcription_11465_p46.txt mismatch: {len(toks)} vs {len(P46_ALL)}")


def main() -> int:
    _load_and_verify_p46_plaintext()
    args = set(sys.argv[1:])
    payload = compute_core()
    if "--full" in args:
        payload["controls"] = compute_full_controls()
    print(json.dumps(payload, indent=2, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
