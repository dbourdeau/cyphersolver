"""Decode the digit groups of Penn LJS 441 (groups.tsv) and test them against random keys.
Key: the ordinary Arabic letter values. The digit gives the figure, the loops under it the power of ten.
Run from the repository root: PYTHONUTF8=1 python targets/ljs441/decode.py [--write]  (--write rewrites reading.tsv)"""
import re, random, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent.parent))
from lang import lm
V = {1:'ايقغ',2:'بكر',3:'جلش',4:'دمت',5:'هنث',6:'وسخ',7:'زعذ',8:'حفض',9:'طصظ'}
def toks(s): return [(int(a), b.count("'") + 2*b.count('"')) for a, b in re.findall(r"""(\d)(['"]*)""", s)]
def dec(t): return ''.join(V[d][k] for d, k in t)
R = [l.rstrip('\n').split('\t') for l in open(H/'groups.tsv', encoding='utf8') if l[0] != '#']
W = set()
C = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else H.parent.parent/'lang'/'corpora'
for f in ('ar-safadi-kashf','ar-umari-tarif','ar-safi-hilli-diwan','ar-ibn-nubata-diwan','ar-classical-poetry'):
    if (C/(f+'.txt')).exists(): W |= set(lm.norm(open(C/(f+'.txt'), encoding='utf8').read(), 'arabic', spaces=True).split())
SLIP = {("33v", "13'3'7'2\""): 'ال[ش]عر'}      # one loop short on the page (30 written for 300)
def word(r): return SLIP.get((r[0], r[2]), dec(toks(r[2])))
if '--write' in sys.argv:
    open(H/'reading.tsv', 'w', encoding='utf8', newline='\n').write(''.join('\t'.join([r[0], r[2], word(r), r[4], r[3]]) + '\n' for r in R)); sys.argv.remove('--write')
for r in R: print('\t'.join([r[0], r[2], word(r), r[4], r[3]]))
u = {r[2] for r in R}; L = [(d, k) for d in V for k in range(len(V[d]))]; rng = random.Random(1); c = []
for _ in range(500):
    q = L[:]; rng.shuffle(q); m = dict(zip(L, q)); m[(1,0)] = (1,0); c.append(sum(dec([m[y] for y in toks(x)]) in W for x in u))
print('groups', len(R), 'digits', sum(len(toks(r[2])) for r in R), 'distinct', len(u), 'in word list', sum(dec(toks(x)) in W for x in u), 'random keys: mean %.2f max %d' % (sum(c)/500, max(c)), 'word list', len(W))
