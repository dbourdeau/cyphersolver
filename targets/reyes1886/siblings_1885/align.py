#!/usr/bin/env python3
"""Align reyes1886 cipher transcriptions with their contemporary translations.

python3 -I -B align.py KEY.tsv cipher_A.txt plain_A.txt [cipher_B.txt plain_B.txt ...]
Criterion: CRITERION.md. Abbreviations Ud, qe, pa in the translation are spelled out.
"""
import collections, random, re, sys, unicodedata

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z' or c == '\u0303')

def letters(word):
    w = unicodedata.normalize('NFD', word.lower())
    w = w.replace('n\u0303', 'N')
    return ''.join(c for c in w if 'a' <= c <= 'z' or c == 'N').replace('N', 'ñ')

ABBR = {'ud': 'usted', 'qe': 'que', 'pa': 'para'}

def read_plain(path):
    text = ' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#'))
    text = text.replace('-\n ', '').replace('- ', '')
    return ''.join(ABBR.get(letters(w), letters(w)) for w in text.split())

def read_cipher(path):
    toks = []  # (group or None, letter or None)
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'):
            continue
        for w in line.split():
            if re.fullmatch(r'\d{2}\??', w):
                toks.append((w, None))
            else:
                toks += [(None, c) for c in ABBR.get(letters(w), letters(w))]
    return toks

def align(toks, key, plain):
    val = [c if g is None else key.get(g.rstrip('?')) for g, c in toks]
    n, m = len(toks), len(plain)
    NEG = -10**9
    S = [[NEG] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    S[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            s = S[i][j]
            if s == NEG:
                continue
            def put(a, b, v):
                if s + v > S[a][b]:
                    S[a][b] = s + v
                    B[a][b] = (i, j)
            if i < n and j < m:
                v = val[i]
                put(i + 1, j + 1, 0 if v is None else (2 if v == plain[j] else -1))
            if i < n and toks[i][0] and plain[j:j + 2] == 'ch':
                put(i + 1, j + 2, 0 if val[i] is None else (2 if val[i] == 'ch' else -2))
            if i < n:
                put(i + 1, j, -2)
            if j < m:
                put(i, j + 1, -2)
    out = [''] * n
    i, j = n, m
    while i or j:
        a, b = B[i][j]
        if a < i:
            out[a] = plain[b:j]
        i, j = a, b
    return val, out

def sure(toks, val, out, k):
    g = toks[k][0]
    if g.endswith('?') or not out[k]:
        return False
    hits = 0
    for d in (-3, -2, -1, 1, 2, 3):
        x = k + d
        if 0 <= x < len(toks) and val[x] is not None and val[x] == out[x]:
            hits += 1
    return hits >= 4

def run(key, docs):
    obs = collections.defaultdict(list)
    agree = total = 0
    for name, toks, plain in docs:
        val, out = align(toks, key, plain)
        for k, (g, _) in enumerate(toks):
            if g and sure(toks, val, out, k):
                obs[g].append((out[k], name))
                if g in key:
                    total += 1
                    agree += out[k] == key[g]
    return obs, agree, total

def main():
    key = {}
    for l in open(sys.argv[1], encoding='utf-8'):
        if not l.startswith('#') and l.strip():
            f = l.split('\t')
            key[f[0]] = f[1]
    files = sys.argv[2:]
    docs = [(files[i].split('_')[-1].split('.')[0], read_cipher(files[i]), read_plain(files[i + 1]))
            for i in range(0, len(files), 2)]
    obs, agree, total = run(key, docs)
    rng = random.Random(1885)
    groups = list(key)
    ctl = []
    for _ in range(200):
        vals = [key[g] for g in groups]
        rng.shuffle(vals)
        _, a, t = run(dict(zip(groups, vals)), docs)
        ctl.append((a / t if t else 0.0, t))
    print('groups per doc:', {n: sum(1 for g, _ in t if g) for n, t, _ in docs})
    print(f'gate: {agree}/{total} = {agree / total:.3f} sure known-group occurrences agree')
    print(f'controls (200 permuted keys): best rate {max(r for r, _ in ctl):.3f}, most sure occurrences {max(t for _, t in ctl)}')
    for g in sorted(obs):
        c = collections.Counter(v for v, _ in obs[g])
        if g not in key:
            verdict = 'conflict' if len(c) > 1 else ('confirmed' if sum(c.values()) >= 2 else 'seen once')
            where = sorted({n for _, n in obs[g]})
            print(f'NEW {g}\t{dict(c)}\t{verdict}\t{where}')
        elif any(v != key[g] for v in c):
            print(f'DIFF {g}\tkey={key[g]}\t{dict(c)}\t{[n for v, n in obs[g] if v != key[g]]}')

if __name__ == '__main__':
    main()
