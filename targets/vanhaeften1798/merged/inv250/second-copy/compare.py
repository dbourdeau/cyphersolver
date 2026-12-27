#!/usr/bin/env python3
"""First copy against the second, blind one. Usage: python3 compare.py   (standard library only)
Words and letters are compared without case and punctuation; accents count. Struck words, in square brackets, are only in the second copy and count as differences."""
import re, difflib, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
def second(n):   # without the heading and the closing, which the first copy leaves out
    L = open(H + f'no{n}-clear.txt', encoding='utf-8').read().split('\n')
    i = next(k for k, l in enumerate(L) if l.startswith('Hoog Edele')); j = next(k for k, l in enumerate(L) if l.startswith('Ik heb de eer &a'))
    return [re.sub(r'-$', '=', l) for l in L[i + 1:j]]
def first(n):
    p = H + f'first-no{n}-decipher.txt'
    return [l for l in open(p if os.path.exists(p) else H + f'../no{n}-decipher.txt', encoding='utf-8').read().split('\n') if l and l[0] != '#']
def words(L): return [w for w in '\n'.join(L).replace('=\n', '').replace('\n', ' ').split() if re.search(r'\w', w)]
fold = lambda w: re.sub(r'[^\w]', '', w).lower()
ops = lambda a, b: difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
T = [0] * 4
for n in ('10', '17', '19'):
    a, b = words(first(n)), words(second(n)); A, B = [*map(fold, a)], [*map(fold, b)]; la, lb = ''.join(A), ''.join(B)
    s = sum(j - i for o, i, j, _, _ in ops(A, B) if o == 'equal'); ls = sum(j - i for o, i, j, _, _ in ops(la, lb) if o == 'equal')
    x = (s, max(len(a), len(b)), ls, max(len(la), len(lb))); T = [p + q for p, q in zip(T, x)]
    print(f'N° {n}: words {x[0]} of {x[1]}, letters {x[2]} of {x[3]}')
    for o, i, j, k, l in ops(A, B):
        if o != 'equal': print('   first:', ' '.join(a[i:j]) or '-', '| second:', ' '.join(b[k:l]) or '-')
print(f'all: words {T[0]} of {T[1]} ({T[0]/T[1]:.3f}), letters {T[2]} of {T[3]} ({T[2]/T[3]:.3f})')
start = {'48R': ('10', 0), '49L': ('10', 13), '51R': ('10', 31), '52L': ('10', 49), '77R': ('19', 0), '78L': ('19', 14), '80R': ('19', 32), '81L': ('19', 50)}
R = {(n, int(l[1:3])): l.split()[1:] for n in ('10', '19') for l in open(H + f'../no{n}-cipher.txt', encoding='utf-8') if l[0] == 'L'}
tot = same = 0
for l in open(H + 'cipher-sample.txt', encoding='utf-8'):
    if l[0] == '#': continue
    p, *g = l.split(); n, o = start[p[:3]]; f = R[n, o + int(p[4:])]; assert len(f) == len(g); tot += len(g); same += sum(map(str.__eq__, f, g))
    for u, v in zip(f, g):
        if u != v: print(f'cipher N° {n}, scan {p}: first {u} | second {v}')
print('cipher groups the same:', same, 'of', tot)
