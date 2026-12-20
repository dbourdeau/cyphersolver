#!/usr/bin/env python3
"""Pre-registered held-out measurement of Key K5 on fresh unspent Casimir dispatches (0104R French + 0107R German).

Uses ONLY the Cyphersolver repository's built-in lexicons (lang/lexicons/fr.json.gz, de.json.gz),
built-in 17th-c corpora (lang/corpora/de-dta-1630-1670.txt, fr-gutenberg.txt, freq>=5), and
built-in 17th-c 5-gram language models (fr-1600-letters, de-1640s).

Usage:
    python3 targets/casimir1631/scripts/mesure_k5.py \
        targets/casimir1631/key_k5.tsv \
        targets/casimir1631/transcriptions/heldout_0104_0107_arbitrated.txt \
        [--show]
"""
import gzip
import json
import os
import random
import re
import statistics
import sys
import unicodedata
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, ROOT)
from lang import lm  # noqa: E402

SEED = 20261220
N_CONTROLS = 200
CLITICS = {
    "de", "le", "la", "les", "des", "ce", "ne", "se", "en", "au", "du", "et", "ou",
    "un", "une", "est", "son", "ses", "sur", "par", "qui", "que",
    "in", "zu", "im", "am", "die", "der", "das", "den", "dem", "und", "von", "mit", "sich", "nicht",
    "d", "l", "n", "c", "s",
}


def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe').replace('æ', 'ae').replace('ß', 'ss'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s)


def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        key[p[0].strip()] = p[1].strip()
    return key


def load_units(path):
    units = []
    letter = None
    for line in open(path, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        if line.startswith('# LETTRE'):
            letter = line.split()[2]
            continue
        if line.startswith('#'):
            continue
        g = line.split('.')
        if any(x.startswith('K') for x in g):
            continue
        units.append((letter, g))
    return units


def build_lexicon():
    lex = set()
    for fn in [os.path.join(ROOT, 'lang/lexicons/fr.json.gz'), os.path.join(ROOT, 'lang/lexicons/de.json.gz')]:
        for w in json.load(gzip.open(fn, 'rt', encoding='utf-8')):
            nw = norm(w)
            if nw:
                lex.add(nw)
    for fn in [os.path.join(ROOT, 'lang/corpora/de-dta-1630-1670.txt'), os.path.join(ROOT, 'lang/corpora/fr-gutenberg.txt')]:
        c = Counter(norm(w) for w in re.findall(r'[A-Za-zÀ-ÿß]+', open(fn, encoding='utf-8', errors='ignore').read()))
        for w, cnt in c.items():
            if cnt >= 5 and len(w) >= 3:
                lex.add(w)
    lex3 = {w for w in lex if len(w) >= 3}
    lex4 = {w for w in lex if len(w) >= 4}
    allowed_part = lex4 | CLITICS
    pref3 = {w[:i] for w in lex3 for i in range(1, len(w) + 1)}
    prefP = {w[:i] for w in allowed_part for i in range(1, len(w) + 1)}
    return lex3, allowed_part, pref3, prefP


def readable_single(g, key, lex3, pref3):
    sets = [key[x] for x in g]
    n = len(sets)
    def rec(i, pre):
        if i == n:
            return pre in lex3
        if pre and pre not in pref3:
            return False
        for ch in sets[i]:
            if rec(i + 1, pre + ch):
                return True
        return False
    return rec(0, '')


def readable_strict_seg(g, key, lex3, allowed_part, pref3, prefP):
    if readable_single(g, key, lex3, pref3):
        return True
    sets = [key[x] for x in g]
    n = len(sets)
    if n < 6:
        return False
    max_parts = 2 if n <= 9 else 3
    spans = [[] for _ in range(n)]
    for i in range(n):
        def dfs(pos, pre):
            if pos > i and pre in allowed_part:
                if len(pre) > 1 or (pos < n and any(v in sets[pos] for v in 'aeiouyh')):
                    spans[i].append((pos, len(pre) >= 4))
            if pos == n or (pre and pre not in prefP):
                return
            for ch in sets[pos]:
                dfs(pos + 1, pre + ch)
        dfs(i, '')
    vis = {(0, 0, False)}
    q = [(0, 0, False)]
    while q:
        pos, cnt, has4 = q.pop()
        if pos == n and has4:
            return True
        if cnt >= max_parts:
            continue
        for nxt, is4 in spans[pos]:
            st = (nxt, cnt + 1, has4 or is4)
            if st not in vis:
                vis.add(st)
                q.append(st)
    return False


def fold_sets(key, alpha):
    out = {}
    for k, vs in key.items():
        s = []
        for ch in vs:
            c = ch
            if c not in alpha:
                if c == 'v' and 'u' in alpha:
                    c = 'u'
                elif c == 'j' and 'i' in alpha:
                    c = 'i'
            if c in alpha and c not in s:
                s.append(c)
        out[k] = [alpha.index(c) for c in s]
    return out


def viterbi_units(unit_list, key_idx, model, beam_w=24):
    A = model.A
    sp = model.alpha.index(' ')
    lp = model.lp.reshape((A,) * 5)
    tot = 0.0
    nchars = 0
    for g in unit_list:
        states = {(sp, sp, sp, sp): 0.0}
        for tok in g:
            nxt = {}
            for ctx, sc in states.items():
                a, b, c, d = ctx
                row = lp[a, b, c, d]
                for ci in key_idx[tok]:
                    s2 = sc + float(row[ci])
                    nk = (b, c, d, ci)
                    if nk not in nxt or s2 > nxt[nk]:
                        nxt[nk] = s2
            if len(nxt) > beam_w:
                states = dict(sorted(nxt.items(), key=lambda x: x[1], reverse=True)[:beam_w])
            else:
                states = nxt
        best = max(sc + float(lp[a, b, c, d, sp]) for (a, b, c, d), sc in states.items())
        tot += best
        nchars += len(g) + 1
    return tot / nchars


def main():
    key = load_key(sys.argv[1])
    units = load_units(sys.argv[2])
    show = '--show' in sys.argv

    lex3, allowed_part, pref3, prefP = build_lexicon()
    elig = [(L, g) for L, g in units if len(g) >= 3 and all(x in key for x in g)]
    excl = [(L, g) for L, g in units if len(g) >= 3 and not all(x in key for x in g)]

    s_seg = sum(1 for _, g in elig if readable_strict_seg(g, key, lex3, allowed_part, pref3, prefP)) / len(elig)
    s_sin = sum(1 for _, g in elig if readable_single(g, key, lex3, pref3)) / len(elig)

    nums = sorted(key)
    vals = [key[n] for n in nums]
    rnd = random.Random(SEED)
    cs_seg, cs_sin = [], []
    for _ in range(N_CONTROLS):
        v = vals[:]
        rnd.shuffle(v)
        ck = dict(zip(nums, v))
        cs_seg.append(sum(1 for _, g in elig if readable_strict_seg(g, ck, lex3, allowed_part, pref3, prefP)) / len(elig))
        cs_sin.append(sum(1 for _, g in elig if readable_single(g, ck, lex3, pref3)) / len(elig))

    mx_seg, mn_seg, sd_seg = max(cs_seg), statistics.mean(cs_seg), statistics.stdev(cs_seg)
    mx_sin, mn_sin, sd_sin = max(cs_sin), statistics.mean(cs_sin), statistics.stdev(cs_sin)

    print(f"lexicon_size(len>=3)={len(lex3)} eligible={len(elig)} excluded={len(excl)}")
    print(f"PRIMARY_1 S_seg   = {s_seg:.3f}  controls(N={N_CONTROLS}) max={mx_seg:.3f} mean={mn_seg:.3f} z={(s_seg-mn_seg)/sd_seg:+.1f} margin={s_seg-mx_seg:+.3f}")
    for Lt in sorted({L for L, _ in elig}):
        e = [g for L, g in elig if L == Lt]
        hits = sum(1 for g in e if readable_strict_seg(g, key, lex3, allowed_part, pref3, prefP))
        print(f"  {Lt} S_seg   = {hits}/{len(e)} = {hits/len(e):.3f}")
    p1_pass = (s_seg >= 0.85 and s_seg >= mx_seg + 0.30)
    print(f"PRIMARY_1 VERDICT: {'PASS' if p1_pass else 'FAIL'} (bar: S_seg>=0.85 and margin>=+0.30)")

    print(f"DIAGNOSTIC S_single = {s_sin:.3f}  controls(N={N_CONTROLS}) max={mx_sin:.3f} mean={mn_sin:.3f} z={(s_sin-mn_sin)/sd_sin:+.1f} margin={s_sin-mx_sin:+.3f}")
    for Lt in sorted({L for L, _ in elig}):
        e = [g for L, g in elig if L == Lt]
        hits = sum(1 for g in e if readable_single(g, key, lex3, pref3))
        print(f"  {Lt} S_single = {hits}/{len(e)} = {hits/len(e):.3f}")

    # Primary 2: Cyphersolver 17th-c 5-gram LM Viterbi per language
    p2_pass = True
    for Lt, model_name in [('0104R', 'fr-1600-letters'), ('0107R', 'de-1640s')]:
        ulist = [g for L, g in elig if L == Lt]
        if not ulist:
            continue
        model = lm.load(model_name)
        kidx = fold_sets(key, model.alpha)
        real = viterbi_units(ulist, kidx, model)
        rnd2 = random.Random(SEED)
        knums = sorted(kidx)
        kvals = [kidx[n] for n in knums]
        cs_lm = []
        for _ in range(N_CONTROLS):
            vv = kvals[:]
            rnd2.shuffle(vv)
            cs_lm.append(viterbi_units(ulist, dict(zip(knums, vv)), model))
        mn_l, sd_l, mx_l = statistics.mean(cs_lm), statistics.stdev(cs_lm), max(cs_lm)
        z_l = (real - mn_l) / sd_l
        ok = (real > mx_l and z_l >= 4.0)
        p2_pass = p2_pass and ok
        print(f"PRIMARY_2 LM({Lt}, {model_name}): units={len(ulist)} real={real:.3f} ctrl_mean={mn_l:.3f} ctrl_max={mx_l:.3f} z={z_l:+.1f} -> {'PASS' if ok else 'FAIL'}")

    print(f"OVERALL VERDICT: {'PASS' if (p1_pass and p2_pass) else 'FAIL'}")

    if show:
        print("\n--- UNIT BREAKDOWN ---")
        for L, g in elig:
            ok1 = readable_single(g, key, lex3, pref3)
            ok2 = readable_strict_seg(g, key, lex3, allowed_part, pref3, prefP)
            tag = 'OK1' if ok1 else ('OK2' if ok2 else '--')
            print(f"{L} {'.'.join(g):42s} {tag}")


if __name__ == '__main__':
    main()
