#!/usr/bin/env python3
"""Decoder with a letter model for the Serristori figure cipher (lane r4f2). Free; no API calls.

As dec2.py (one stream per page; units = key entries of two or three figures, unknown pairs, lone figures), but the
segmentation is chosen by a beam search that scores the letters produced by the known units with the Italian letter
4-gram model of ../work_fable/build_lm.py (data/099/significant/serristori/r2/lm/ser.{1..4}); an unknown pair costs
UNK and breaks the letter context, a lone figure costs LONE. So the pairing is decided by whether the known values
give Italian, not by how many units happen to be in the key.

usage: dec3.py KEY FILE [--text] [--lines L03,L04] [--unk 4.2] [--lone 9] [--beam 400] [--stats]
Key file: "<figures> <value>"; "%" comment; value "-" = null; values in capitals (VE, S., SS ...) are word signs
(fixed cost WORD, context kept empty).
"""
import bisect
from pathlib import Path
import numpy as np

with np.load(Path(__file__).with_name("italian_model.npz")) as model:
    T = [None] + [model[f"n{n}"] for n in range(1, 5)]


def lp(ctx, ch):
    """log P(ch | last up to 3 letters of ctx)."""
    c = ctx[-3:]
    idx = 0
    for x in c + ch:
        idx = idx * 26 + (ord(x) - 97)
    return float(T[len(c) + 1][idx])

def norm(s):
    return s.replace("y", "9")

def letters(v):
    return "".join(ch for ch in v.lower().replace("v", "u").replace("j", "i") if "a" <= ch <= "z")

def load_key(path):
    key = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("%")[0].strip()
        if not line:
            continue
        p = line.split()
        key[norm(p[0])] = p[1]
    return key

def segment(s, key, unk=4.2, lone=9.0, word=2.5, beam=400, single=2.5):
    n = len(s)
    # states[i] = dict ctx -> (score, backpointer)
    states = [dict() for _ in range(n + 1)]
    states[0][""] = (0.0, None, None)
    for i in range(n):
        if not states[i]:
            continue
        items = sorted(states[i].items(), key=lambda kv: -kv[1][0])[:beam]
        for ctx, (sc, _, _v) in items:
            cands = []
            for L in (3, 2, 1):
                if i + L <= n:
                    u = s[i:i + L]
                    if u in key and "?" not in u:
                        pen = single if L == 1 else 0.0
                        for v in key[u].split("|"):
                            if v == "-":
                                cands.append((L, sc - 0.5 - pen, ctx, v))
                            elif v[0].isupper():
                                cands.append((L, sc - word - pen, "", v))
                            else:
                                c2, add = ctx, 0.0
                                for ch in letters(v):
                                    add += lp(c2, ch); c2 = (c2 + ch)[-3:]
                                cands.append((L, sc + add - pen, c2, v))
                    elif L == 2:
                        cands.append((2, sc - unk, "", None))
            cands.append((1, sc - lone, "", None))
            for L, c, c2, v in cands:
                cur = states[i + L].get(c2)
                if cur is None or c > cur[0]:
                    states[i + L][c2] = (c, (i, ctx), v)
    # backtrack
    ctx = max(states[n].items(), key=lambda kv: kv[1][0])[0]
    total = states[n][ctx][0]
    units, i = [], n
    while i > 0:
        sc, (j, pctx), v = states[i][ctx]
        units.append((j, s[j:i], v)); i, ctx = j, pctx
    return units[::-1], total

def read_lines(path):
    r = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        p = line.split()
        if len(p) >= 2:
            r.append((p[0].split("+")[0], p[1]))
    return r

def decode(lines, key, **kw):
    stream, starts = "", []
    for name, f in lines:
        starts.append(len(stream)); stream += norm(f)
    units, total = segment(stream, key, **kw)
    out = [(name, []) for name, _ in lines]
    for pos, u, v in units:
        k = bisect.bisect_right(starts, pos) - 1
        out[k][1].append((u, v))
    return out, total

def text_of(units):
    t = []
    for u, v in units:
        if v is None:
            t.append("[" + u + "]")
        elif v != "-":
            t.append(v)
    return " ".join(t)
