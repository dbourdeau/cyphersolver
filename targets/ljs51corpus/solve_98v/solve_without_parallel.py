"""98v.10: the search of solve.py with the language model rebuilt WITHOUT Ibn Nubata's epigram (every verse of the corpus that has
'atiqa, 'lam arda...', or 'arduha next to its lines), so that the parallel cannot have steered the search.
Run from the repository root: PYTHONUTF8=1 python targets/ljs51corpus/solve_98v/solve_without_parallel.py [restarts]"""
import sys, collections, math
R = int(sys.argv[1]) if len(sys.argv) > 1 else 300
sys.path.insert(0, 'targets/ljs51corpus/solve_98v')
import solve as S
import numpy as np
V = open('lang/corpora/ar-classical-poetry.txt', encoding='utf8').read().split('\n'); W = [S.lm.norm(l, 'arabic28') for l in V]
hit = [i for i, l in enumerate(W) if 'لم ارضها' in l and 'رفوت' in l]
drop = {j for i in hit for j in range(i - 2, i + 4)}
print('epigram at', hit, [W[i] for i in hit], 'dropped', len(drop))
keep = ' '.join(l for i, l in enumerate(W) if i not in drop and l)
print('left in the corpus: lam ardaha', keep.count(' لم ارضها '), ' fa-jab', keep.count(' فاعجب '), ' atiqa', keep.count(' عتيقه '))
m2 = S.lm.DenseLM.build(keep, 5, S.ALPHA)
S.m = m2; S.LP = np.asarray(m2.lp, dtype=np.float32); S.U = collections.Counter(keep.split()); S.N = sum(S.U.values())
out, *_ = S.solve(S.GROUPS, R, seed=77)
for nme, f in (('char', lambda x: x[0]), ('word', lambda x: x[1]), ('sum', lambda x: x[0] + x[1])):
    print('by', nme)
    for x in sorted(out, key=f, reverse=True)[:6]: print(f'  {x[0]:8.2f} {x[1]:8.2f} {x[2]}')
for w in ['خ ث', 'د ث', 'خ د', 'ك ث', 'ص ث', 'س ث', 'د ح']:
    a, b = w.split(); t = f'لي فروه لم ارضها طولا جعلت عرضها عتيقه {a}برتها فاعجب ور{b}ت ارضها'
    print(f'{m2.score("    " + t + " "):8.2f} {S.wscore(t.split()):8.2f} {t}')
