"""Rebuild decryption.txt from copies/established/ with the key of the parent folder. Standard library only: python3 decode.py [check]
Values: ../key.tsv + ../key_addendum_2026-12-01.tsv through ../decrypt.py, unchanged; then the next-letter rule (S. Tomokiyo; ../../genova1418/KEY-K1.md); then CODES.tsv.
{x} = code word published before from other letters; [t] = no value; (°) = cancelled sign; a/b = the duplicate (191) shows, or may show, b. Nothing is corrected.
"""
import importlib.util
import re
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('cg12', H.parent / 'decrypt.py')
D = importlib.util.module_from_spec(sp)
sp.loader.exec_module(D)
T = D.load_key_tables(H.parent / 'key.tsv')
for a, b in zip(T, D.load_key_tables(H.parent / 'key_addendum_2026-12-01.tsv')):
    a.update(b)
V, S, C, X, _ = T
NEXT = dict(o='n', m='l', v='t', d='c', e='d', r='qu', y='x', a='z', c='b', g='f', h='g', i='h', l='i', n='m', q='p', s='r', t='s', J='c')
NEXTV = dict(b='a', f='e', p='o', x='u', z='y')
SAME = {'4|': '41', '4@': '46', '5@': '56', 'D|': 'Di'}
ORD = "*:',^;=~"
CODES = dict(l.split('\t')[:2] for l in (H / 'CODES.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#')


def canon(t):
    m = re.match(r"^(\d+|[A-Za-zΔ{ℓ]+?)([*:'^,;=~]*)([+.@e|]{0,2})([*:'^,;=~]*)$", t)
    return m[1] + m[3] + ''.join(sorted(set(m[2] + m[4]), key=ORD.index)) if m else t


def value(t):
    m = re.match(r"^(\d+|[A-Za-zΔ{ℓ]+?)([+.@e|]{0,2})([*:'^,;=~]*)$", t)
    if not m or '=' in t or '~' in t:
        return None
    b, v, s = m.groups()
    if v == 'e' and b + v in ('le', 'he', 'xe'):
        b, v = b + v, ''
    under, s = ';' in s, s.replace(';', '')
    if under:
        for c in (b + v + '.' + s, b + v + '_m' + s):
            if c in X:
                return X[c]
    ok, r = D.decode_token(SAME.get(b + v, b + v) + s, *T)
    if ok:
        r = r.replace('*', '')
    else:
        c = NEXTV[b] if v == '' and b in NEXTV else NEXT.get(b) or (C.get(b) if len(v) != 1 else None) or ('y' if b == '{' else None)
        if not c or not (len(b) == 1 or b.isdigit()):
            return None
        r = c + ''.join(V[x] for x in v)
        r = (r[0] if '*' in s and r[0] in 'lrsfn' else '') + r + ''.join(S.get(x, '') for x in s if x != '*')
    return r + 'm' if under else r


def one(t):
    t = t.replace('?', '')
    if '°' in t:
        return '(°)'
    t = canon(t)
    return '{' + CODES[t] + '}' if t in CODES else value(t) or f'[{t}]'


def show(t):
    return t if t[0] == '<' else '/'.join(dict.fromkeys(''.join(one(y) for y in x.split('_')) for x in t.split('/')))


if __name__ == '__main__':
    o = []
    for p in ('p1', 'p2', 'p3', 'p4'):
        for l in (H / 'copies' / 'established' / f'{p}.txt').read_text(encoding='utf8').splitlines():
            n, body = l.split('\t')
            o.append(f'{p}-{n}\t' + ' '.join(show(t) for t in body.split()))
    text = '\n'.join(o) + '\n'
    f = H / 'decryption.txt'
    if sys.argv[1:] == ['check']:
        print('same' if f.read_text(encoding='utf8') == text else 'DIFFERENT')
    else:
        f.write_text(text, encoding='utf8', newline='\n')
