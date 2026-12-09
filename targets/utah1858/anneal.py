"""Monoalphabetic hill-climb on the non-run residue (control: does any key give English?)."""
import sys, random, math
sys.path.insert(0, '.')
from lang import lm
exec(open('targets/utah1858/analyse.py', encoding='utf-8').read().split("from lang import lm")[0])
m = lm.load('en-modern'); A = 'abcdefghijklmnopqrstuvwxyz'
def dec(k): return res.translate(str.maketrans(A, k))
best_all = (-1e9, '')
for restart in range(int(sys.argv[1]) if len(sys.argv) > 1 else 20):
    k = list(A); random.shuffle(k); cur = m.per_char(dec(''.join(k))); T = 0.3
    for it in range(40000):
        i, j = random.sample(range(26), 2); k[i], k[j] = k[j], k[i]
        s = m.per_char(dec(''.join(k)))
        if s > cur or random.random() < math.exp((s-cur)/T): cur = s
        else: k[i], k[j] = k[j], k[i]
        T = max(0.002, T*0.9998)
    if cur > best_all[0]: best_all = (cur, ''.join(k))
    print(restart, round(cur, 3), dec(''.join(k))[:90], flush=True)
print('best', round(best_all[0], 3), best_all[1]); print(dec(best_all[1]))
# reference: real English of same length
