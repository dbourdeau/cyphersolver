# -*- coding: utf-8 -*-
"""Sweep the slip over the notebook key pages (11846/11847), the corrected
Znanie pages and the officers' key page: every start, both orders, reversed
line order, letters counted from the end, with and without the first group.

Trigram scoring only ranks the decodes; it does not tell text from noise
(see NOTES.md).  Run: python sweep_keys.py > sweep_output.txt
"""
import sys, glob, os, math, collections

sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))
TARGETS = os.path.dirname(os.path.dirname(H))  # <repo>/targets


def tpath(*parts):
    return os.path.join(TARGETS, *parts)


def letters(s):
    s = s.lower().replace('ё', 'е')
    return ''.join(c for c in s if c in 'абвгдежзиійклмнопрстуфхцчшщъыьѣэюя')


corp = []
for f in glob.glob(tpath('psrnotebook1907', 'key-*.tsv')):
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('place'):
            continue
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 2 and '/' in p[0]:
            corp.append(p[1])
train = letters(' '.join(corp))
tri = collections.Counter(train[i:i + 3] for i in range(len(train) - 2))
bi = collections.Counter(train[i:i + 2] for i in range(len(train) - 1))


def score(txt):
    t = letters(txt)
    if len(t) < 3:
        return -99
    s = 0.0
    for i in range(len(t) - 2):
        tg = t[i:i + 3]
        s += math.log(tri[tg] / bi[t[i:i + 2]]) if tri[tg] else -6.0
    return s / (len(t) - 2)


print('prose baseline: %.2f ; random: -5.8'
      % score(open(tpath('psrfinland1907', 'reading.md'), encoding='utf-8').read()))
SLIP = "9/1 19/4 34/2 32/1 33/6 25/18 23/9 20/1 23/2 29/2 35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13 30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7 10/3 12/3 9/1 21/2 15/1 22/1 24/1 24/9 21/4 16/5 13/5 26/2".split()
TOK = [(int(t.split('/')[0]), int(t.split('/')[1])) for t in SLIP]


def load_simple(path):
    out = []
    for l in open(path, encoding='utf-8'):
        if not l.strip() or l.startswith('#'):
            continue
        p = l.split(None, 1)
        out.append(p[1].strip() if len(p) > 1 else '')
    return out


def load_place(path):
    d = collections.defaultdict(dict)
    for ln in open(path, encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('place') or ln.startswith('sign'):
            continue
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 2 and '/' in p[0] and p[1]:
            a, b = map(int, p[0].split('/'))
            d[a][b] = p[1]
    return {a: ''.join(v[b] for b in sorted(v)) for a, v in d.items()}


def load_sign(path):
    K = {}
    for ln in open(path, encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('sign'):
            continue
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 2 and p[0].isdigit():
            K[int(p[0])] = p[1]
    return K


keys = {}
for name, fn in [('znanie_p10_v3', 'znanie_p10_v3.txt'),
                 ('znanie_p10_old', 'znanie_p10.txt'),
                 ('znanie_p80_v2', 'znanie_p80_v2.txt'),
                 ('morozov_2ed_p10', 'morozov_2ed_p10.txt'),
                 ('morozov_1ed_p10', 'morozov_1ed_p10.txt')]:
    keys[name] = load_simple(tpath('psrslip1907', fn))
for f in sorted(glob.glob(tpath('psrnotebook1907', 'key-*.tsv'))):
    name = os.path.basename(f)
    K = load_place(f)
    keys['nb_' + name] = [K.get(i, '') for i in range(1, max(K) + 1)]
K = load_sign(tpath('psrofficers1907', 'key.tsv'))
keys['officers_p166'] = [K.get(i, '') for i in range(1, max(K) + 1)]
print('key texts:', {k: len(v) for k, v in keys.items()})


def dec(T, toks, start, swap=False, rev=False, revorder=False):
    out = []
    n = len(T)
    for a, b in toks:
        if swap:
            a, b = b, a
        idx = a + start - 2
        if revorder:
            idx = n - 1 - idx
        if 0 <= idx < n:
            L = T[idx][::-1] if rev else T[idx]
            out.append(L[b - 1] if b <= len(L) else '?')
        else:
            out.append('?')
    return ''.join(out)


allres = []
for name, T in keys.items():
    for skip in (True, False):
        toks = TOK[1:] if skip else TOK
        for swap in (False, True):
            for rev in (False, True):
                for revorder in (False, True):
                    rows = []
                    for start in range(1, len(T) + 1):
                        txt = dec(T, toks, start, swap, rev, revorder)
                        rows.append((score(txt.replace('?', ' ')), txt.count('?'), start, txt))
                    rows.sort(key=lambda r: (-r[0], r[1]))
                    sc, q, s, t = rows[0]
                    allres.append((sc, q, name, int(skip), int(swap), int(rev), int(revorder), s, t))
allres.sort(key=lambda r: (r[1], -r[0]))
print('total configs', len(allres))
for r in allres[:25]:
    print('q=%d %.2f %-22s skip=%d swap=%d rev=%d revord=%d start=%2d %s'
          % (r[1], r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8]))
print('--- best with q<=2 ---')
for r in sorted([x for x in allres if x[1] <= 2], key=lambda r: -r[0])[:15]:
    print('q=%d %.2f %-22s skip=%d swap=%d rev=%d revord=%d start=%2d %s'
          % (r[1], r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8]))
