#!/usr/bin/env python3
"""occ.py CIPHER PLAIN...: for each masked sign, the letters of the decipherment that fall in its place (rule: REGLE-E3.md)."""
import os, re, sys, unicodedata, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
def mod():
    for n in ('replay_letter_E2.py',):
        s = importlib.util.spec_from_file_location('r', os.path.join(os.environ.get('E2DIR', H), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
R = mod(); full = dict(R.full); full['pa'] = 'ya'; full['9'] = 'y'
SAME = {'8xo': '8xo', 'xo': '8xo', '8xu': '8xu', 'xu': '8xu', '5': '5', 'pu': 'pu', 'ul': 'ul'}
VAL = {'5': 'x', '8xo': 'o', '8xu': 'b', 'pu': 'ib', 'ul': 'bs'}   # after folding
def fold(ch):
    c = unicodedata.normalize('NFD', ch.lower())[0]
    if ch in 'çÇ': return 'z'
    return {'v': 'b', 'u': 'b', 'y': 'i', 'j': 'i', 'h': ''}.get(c, c) if 'a' <= c <= 'z' else ''
def plain(path):
    raw = ' '.join(l.split('\t', 1)[-1].rstrip('\n') for l in open(path, encoding='utf-8') if not l.startswith('#'))
    raw = re.sub(r'\(\?\)|\[\.\.\.\]', '', raw); raw = re.sub(r'(?<=\w)[=-]\s+', '', raw).replace('V.E.', 've').replace('VE.', 've')
    out = [(fold(c), i) for i, c in enumerate(raw)]
    return raw, [(c, i) for c, i in out if c]
def run(name, cipher, pl):
    raw, B = plain(pl); b = ''.join(c for c, _ in B); a = ''; marks = []
    for lab, ts in R.load(cipher):
        for i, t in enumerate(ts):
            if t in SAME: marks.append((len(a), SAME[t], lab)); continue
            if t == 'pa' and i + 1 < len(ts) and ts[i + 1] in ('Y4', '&a'): continue
            v = full.get(t, ''); a += '' if v == '|' else ''.join(fold(c) for c in v)
    n, m = len(a), len(b)                       # global alignment: match +2, mismatch -2, gap -1
    S = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): S[i][0] = -i
    for j in range(1, m + 1): S[0][j] = 0       # free gloss prefix (clear opening of the letter)
    for i in range(1, n + 1):
        si, sp, ai = S[i], S[i - 1], a[i - 1]
        for j in range(1, m + 1): si[j] = max(sp[j - 1] + (2 if ai == b[j - 1] else -2), sp[j] - 1, si[j - 1] - 1)
    j = max(range(m + 1), key=lambda q: S[n][q]); i = n; mp = [None] * n
    while i > 0:
        if j > 0 and S[i][j] == S[i - 1][j - 1] + (2 if a[i - 1] == b[j - 1] else -2):
            if a[i - 1] == b[j - 1]: mp[i - 1] = j - 1
            i -= 1; j -= 1
        elif S[i][j] == S[i - 1][j] - 1: i -= 1
        else: j -= 1
    print('##', name, 'decoded letters', n, 'gloss letters', m, 'aligned %.3f' % (sum(x is not None for x in mp) / max(n, 1)))
    for p, sg, lab in marks:
        l = [x for x in mp[max(0, p - 4):p]]; r = [x for x in mp[p:p + 4]]; lk = [x for x in l if x is not None]; rk = [x for x in r if x is not None]
        ok = len(lk) >= 3 and len(rk) >= 3 and l[-1] is not None and r[0] is not None and lk[-1] - lk[0] <= 4 and rk[-1] - rk[0] <= 4
        gap = b[l[-1] + 1:r[0]] if ok else ''
        ctx = raw[max(0, B[lk[0]][1] - 8):B[rk[-1]][1] + 9] if lk and rk and lk[0] < rk[-1] else '-'
        print('%s\t%s\t%s\tgap=%s\t%s' % (sg, lab, 'unreadable' if not ok else 'FOR' if gap == VAL[sg] else 'AGAINST', gap, ctx))
if __name__ == '__main__':
    v = sys.argv[1:]
    for q in range(0, len(v), 3): run(*v[q:q + 3])
