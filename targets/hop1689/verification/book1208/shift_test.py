"""shift_test.py KEY TOKENS CLEAR : same score as measure2.py, word codes given the value of the entry k places away
in the sorted code list (control written in the protocol)."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2', 'scripts'))
from measure2 import load, score, gclass
from fold import words, fold
key = load(sys.argv[1]); tk = open(sys.argv[2]).read().split()
ch = ''.join(words(open(sys.argv[3], encoding='utf8').read()))
c = {}
def F(j, l):
    s = ch[j:j + l]
    if s not in c: c[s] = fold(s)
    return c[s]
def order(g):
    m = re.fullmatch(r'([a-z]?)(\d+)', g)
    return (m[1], int(m[2]))
W = sorted([g for g in key if gclass(g) != 'S'], key=order)
for k in range(-5, 6):
    kk = dict(key)
    for i, g in enumerate(W): kk[g] = key[W[(i + k) % len(W)]]
    a, b = score(tk, F, len(ch), kk)
    print(k, a, b, round(a / b, 3))
