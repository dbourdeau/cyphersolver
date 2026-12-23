#!/usr/bin/env python3
"""Replay of the work on letter E of 23 Dec 2026 (standard library; python3 -I replay_letter_E2.py).
1. T1: K2c and K2c+K2d on the letter of 8 May 1650 against its decipherment of the time, 200 permuted keys, three seeds.
2. T2': each new value against every other value of the key on the letter of 5 April 1650 (F score), and pa = ya on both.
   T2 as first written (recall only) is not replayed: it failed by construction, see REGLE-E2-AMENDEMENT.md.
3. Letter E: word counts of TEXT-E2.txt, and the sure words that do not come out of the decode letter for letter."""
import collections, difflib, importlib.util, os, re, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); U = os.path.dirname(H)
s = importlib.util.spec_from_file_location('k2c', os.path.join(U, 'tools', 'k2c.py')); k = importlib.util.module_from_spec(s); s.loader.exec_module(k)
def lcs(a, b):                       # bit-parallel, same value as k2c.lcs
    m = {}
    for i, c in enumerate(b): m[c] = m.get(c, 0) | 1 << i
    full = (1 << len(b)) - 1; v = full
    for c in a:
        u = v & m.get(c, 0); v = ((v + u) | (v - u)) & full
    return len(b) - bin(v).count('1')
k.lcs = lcs
ALIAS = {'so': '50', 'si': '51', 'EE': 'Ɛ', 's': '4'}
def tok(t):
    t = re.split(r'[?/]', t)[0]
    if t[:1] in 'LFX' and len(t) == 2: t = t.lower()
    if re.match(r'q\d', t): t = '4' + t[1:]
    return ALIAS.get(t, t)
def load(name):
    out = []
    for l in open(os.path.join(H, name), encoding='utf-8'):
        if '\t' not in l or l.startswith(('#', 'cw')): continue
        lab, t = l.rstrip('\n').split('\t', 1); t = re.sub(r'\{clear:[^}]*\}', '', t)
        if not t.startswith('#'): out.append([lab, [tok(x) for x in t.split()]])
    pos = [(i, j) for i, (_, ts) in enumerate(out) for j in range(len(ts))]
    for n, (i, j) in enumerate(pos):          # a '(' closed by ')' within 60 tokens is a true parenthesis
        if out[i][1][j] == '(':
            for a, b in pos[n + 1:n + 61]:
                if out[a][1][b] == '(': break
                if out[a][1][b] == ')': out[i][1][j] = '(('; break
    return out
kc, kk = k.load_key(os.path.join(U, 'keys', 'K2c_penaranda1649_FROZEN.tsv')); d, dk = k.load_key(os.path.join(H, 'K2d_FROZEN.tsv'))
full = dict(kc); full.update(d); full['(('] = '|'; fk = dict(kk); fk.update(dk); fk['(('] = 'C'
def F(q, lines, plain):
    _, a, b = k.score(q, lines, plain); return 2 * lcs(a, b) / (len(a) + len(b))
def rank(sign, value, lines, plain):
    r = {}
    for v in set(full.values()) | {value}:
        q = dict(full); q[sign] = v; r.setdefault('' if v == '|' else k.norm(v), F(q, lines, plain))
    t = r['' if value == '|' else k.norm(value)]
    return t, 1 + sum(x > t for x in r.values()), sum(x == t for x in r.values()) == 1
if __name__ == '__main__':
    m8, p8 = load('L2-M8-31-32.txt'), k.read_plain(os.path.join(H, 'CLAIR-M8-portion.txt'))
    a5, p5 = load('L2-A5-02-07.txt'), k.read_plain(os.path.join(U, 'mesure-K2c', 'T-0405-plain-epoque-HOLDOUT.txt'))
    print('T1, 8 May 1650: K2c %.4f, K2c+K2d %.4f' % (k.score(kc, m8, p8)[0], k.score(full, m8, p8)[0]))
    for seed in (20261223, 1, 2): c = k.controls(full, fk, m8, p8, 200, seed); print('  200 permuted keys, seed %d: median %.3f, best %.3f' % (seed, c[100], c[-1]))
    print("In sample, 5 April 1650: K2c %.4f, K2c+K2d %.4f" % (k.score(kc, a5, p5)[0], k.score(full, a5, p5)[0]))
    print("T2', 5 April 1650 (F score, rank among all values of the key)")
    for g in d:
        n = sum(t.count(g) for _, t in a5)
        if n: t, r, alone = rank(g, full[g], a5, p5); print('  %-4s = %-8s n = %2d  F %.5f  rank %d%s' % (g, full[g], n, t, r, ' alone' if alone else ''))
    for name, L, P in (('5 April', a5, p5), ('8 May', m8, p8)):
        n = 0
        for _, t in L:
            for i, x in enumerate(t):
                if x == 'pa':
                    if i + 1 < len(t) and t[i + 1] in ('Y4', '&a'): t[i] = '(('
                    else: n += 1
        t, r, alone = rank('pa', 'ya', L, P); print('  pa = ya, %s: n = %d  F %.5f  rank %d%s' % (name, n, t, r, ' alone' if alone else ''))
    full['pa'] = 'ya'; HYP = {'5', '8xo', '8xu', 'xu', 'pu', '32', 'fi', 'ul'}
    def f(x):
        x = unicodedata.normalize('NFD', x.lower().replace('ç', 'z').replace('v.e.', 've')); x = ''.join(c for c in x if 'a' <= c <= 'z')
        return x.replace('z', 'i').replace('v', 'b').replace('u', 'b').replace('y', 'i').replace('j', 'i').replace('h', '')
    full['9'] = 'y'; dec = ''; src = []
    for lab, t in load('T-E2-cipher.txt'):
        for i, x in enumerate(t):
            if x == 'pa' and i + 1 < len(t) and t[i + 1] == 'Y4': continue
            v = full.get(x, '#'); v = '' if v == '|' else '#' if v == '#' or x in HYP else f(v); dec += v; src += [lab] * len(v)
    text = ''.join(l for l in open(os.path.join(H, 'TEXT-E2.txt'), encoding='utf-8') if not l.startswith('#')); b = ''; span = []
    for w in text.split():
        c = 'unresolved' if '‹' in w else 'restored' if '[' in w else 'probable' if '{' in w else 'sure'
        q = f(w.replace('aqui', 'aqua').replace('quitase', 'quatase')); span.append((w, c, len(b), len(b) + len(q))); b += q
    mp = [None] * len(b)
    for x in difflib.SequenceMatcher(None, dec, b, autojunk=False).get_matching_blocks():
        for i in range(x.size): mp[x.b + i] = x.a + i
    C = collections.Counter(c for _, c, _, _ in span); N = len(span)
    print('Letter E:', N, 'words;', ', '.join('%d %s (%.1f %%)' % (C[c], c, 100 * C[c] / N) for c in ('sure', 'probable', 'restored', 'unresolved')))
    odd = [w for w, c, p, q in span if c == 'sure' and (None in mp[p:q] or any(mp[i + 1] != mp[i] + 1 for i in range(p, q - 1)))]
    print('sure words not aligned as one run (doubled letters, or a tie of the aligner):', len(odd), odd)
