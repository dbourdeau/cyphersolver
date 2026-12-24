# Control: the same solver on 20 shuffles of the f.115r sign stream (word lengths kept, signs permuted
# across the whole passage). If the German reading were an artefact of the solver and the language model,
# shuffled text would score as well as the real one.
import random, run, statistics
st = run.parse('ct_115r_firstpass.txt', use_clear=False)
real = run.solve(st, R=24, I=400000, seed=505, T0=3.0, beta=2.0)[0][0]
syms = [x for x in st if x[0] == 's']
scores = []
for k in range(20):
    rnd = random.Random(1000 + k)
    perm = syms[:]; rnd.shuffle(perm)
    it = iter(perm)
    sh = [next(it) if x[0] == 's' else x for x in st]
    best = run.solve(sh, R=24, I=400000, seed=600 + k, T0=3.0, beta=2.0)[0]
    scores.append(best[0])
    if k < 2: print('shuffle', k, round(best[0], 1), run.render(sh, best[1])[:160])
print('real best score', round(real, 1))
print('shuffled best scores: max', round(max(scores), 1), 'median', round(statistics.median(scores), 1), 'min', round(min(scores), 1))
