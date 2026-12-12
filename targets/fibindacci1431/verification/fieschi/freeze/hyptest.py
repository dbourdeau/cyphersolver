"""Held-out test of a frozen reading of one sign (PROTOCOL.md): give the sign each candidate value in turn (every
letter of the key's alphabet and every word value), the rest of the key fixed, and rank the candidates by the
frozen coverage score on the pooled settled texts. usage: python -I hyptest.py key.tsv lex.txt SIGN HYP base_extra file ...
base_extra: 'none' or NAME=VALUE (an extra sign added to the key for the run, e.g. NEW:S=d)."""
import sys, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key
from measure import segments, coverage, load_lex
keyf, lexf, sign, hyp, extra = sys.argv[1:6]; paths = sys.argv[6:]
L, W, N = load_key(keyf); lex = load_lex(lexf)
if extra != 'none':
    n, v = extra.split('='); (L if len(v) == 1 else W)[n] = v
cands = sorted(set(L.values())) + sorted(set(W.values()))
res = []
for c in cands:
    L2, W2 = dict(L), dict(W); L2.pop(sign, None); W2.pop(sign, None)
    (L2 if len(c) == 1 else W2)[sign] = c
    res.append((coverage(segments(paths, L2, W2, N), lex)[0], c))
res.sort(reverse=True)
rank = [c for _, c in res].index(hyp) + 1
print(f'sign {sign}: hypothesis {hyp!r} rank {rank} of {len(res)}; score {dict((c, s) for s, c in res)[hyp]:.4f}; best {res[0][1]!r} {res[0][0]:.4f}; second {res[1][1]!r} {res[1][0]:.4f}')
print('all:', ' '.join(f'{c}:{s:.4f}' for s, c in res))
