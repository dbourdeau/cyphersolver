# compare-second-reading.py (comparer.py of the autumn lot, paths changed, restricted to the autumn pieces) : mots chiffres de notre lecture retrouves, a leur place, dans la seconde lecture (orthographe normalisee) ; personnes en P###
import re, os, sys, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import norm
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # verification/
L2 = {}
for i in '1234':
    for l in open(f'{D}/autumn/second-reading/lecteur2-{i}.txt', encoding='utf-8'):
        m = re.match(r'\W*(\d{3}[GD])\W*:\W*(.*)', l)
        if m: L2[m[1]] = L2.get(m[1], '')+' '+m[2]
P = {'3 A': '346D 347G 347D 348G 348D 349G 349D 350D 351G 351D 352G 352D', '15 ': '379D 380G 380D 381G 381D 382G 382D 383G 383D', '26 ': '384D 385G 385D 386G 386D 387G 387D', '2 O': '388D 389G 389D 390D', 'Fra': '339G 339D 340G 340D 341G 341D 342G 342D 343G 343D 344G 344D 345D', '6 J': '051D 052G 052D'}
def n2(w):
    m = re.search(r'P(\d{3})', w)
    return 'P'+m[1] if m else re.sub(r'(.)\1', r'\1', norm(w))
def lettres(ws):
    s = []; o = []
    for k, w in enumerate(ws): s += list(w); o += [k]*len(w)
    return s, o
T = [0, 0]
for b in re.split(r'(?m)^## ', open(f'{D}/reading_source.txt', encoding='utf-8').read())[1:]:
    if b[:3] not in P or b.startswith('Fragment, view'): continue
    t, x = b.split('\n', 1); W = []; C = []
    for m in re.finditer(r'\{([^}]*)\}|<([\d.,]+)\|([^>]*)>', x):
        if m[1] is not None:
            for w in m[1].split(): W.append(n2(w)); C.append(None)
        else:
            n = m[2].split('.')[0].strip(','); per = int(n) >= 723
            W.append('P'+n if per else n2(m[3])); C.append(None if per or m[3] == '?' or '[' in m[3] else m[3])
    pg = P[t[:3]].split(); assert all(p in L2 for p in pg), [p for p in pg if p not in L2]
    a, oa = lettres(W); c, _ = lettres([n2(w) for p in pg for w in L2[p].split()])
    ok = [0]*len(W)
    for i, j, n in difflib.SequenceMatcher(None, a, c, autojunk=False).get_matching_blocks():
        for k in range(n): ok[oa[i+k]] += 1
    tot = [k for k in range(len(W)) if C[k] is not None and W[k]]; bon = [k for k in tot if ok[k] == len(W[k])]
    T[0] += len(bon); T[1] += len(tot); print(t[:20], f'{len(bon)}/{len(tot)} = {int(1000*len(bon)/len(tot))/1000}')
    if '-v' in sys.argv: print('   ', ' '.join(C[k] for k in tot if ok[k] != len(W[k])))
print('ensemble', f'{T[0]}/{T[1]} = {int(1000*T[0]/T[1])/1000}')
