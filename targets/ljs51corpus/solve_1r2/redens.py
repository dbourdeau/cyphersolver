"""Route 2: ensemble of the red-letter classifier over cut-out settings (threshold, dot distance) and 5 seeds.
Prints the control on verse 1 by confidence band and the verse 2 letters. Run from the main checkout."""
import subprocess, sys, numpy as np, json, collections
sys.path.insert(0, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2')
import redcnn as C
O = C.O
nets = [C.train(C.X, C.y, 60, s) for s in range(5)]
Ps = []; 
for th in (50, 60, 70, 80, 95):
    for near in (10, 16):
        subprocess.run([sys.executable, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/red1r2.py', str(th), str(near)], check=True, capture_output=True)
        d = np.load(O + 'red_1r/red1r.npz', allow_pickle=True); X1, m1 = d['X'], d['meta']
        P = C.prob(nets, X1); P[X1.reshape(len(X1), -1).sum(1) < 8] = 1.0 / len(C.cls); Ps.append(P)
P = np.mean(Ps, 0); cls = C.cls
bands = collections.defaultdict(lambda: [0, 0]); t1 = t3 = n = 0; out = {}
for k, (i, L) in enumerate(m1):
    r = np.argsort(-P[k])[:4]; top = [(cls[j], round(float(P[k][j]), 2)) for j in r]; out[i] = top
    if L:
        n += 1; ok = top[0][0] == L; t1 += ok; t3 += L in [t[0] for t in top[:3]]
        b = '>=0.5' if top[0][1] >= 0.5 else '0.3-0.5' if top[0][1] >= 0.3 else '<0.3'; bands[b][0] += ok; bands[b][1] += 1
    else:
        print(i, ' '.join('%s %.2f' % t for t in top))
print('control verse 1: n=%d top1 %d top3 %d' % (n, t1, t3), {b: tuple(v) for b, v in bands.items()})
json.dump(out, open('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/redens_out.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
subprocess.run([sys.executable, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/red1r2.py', '70', '14'], check=True, capture_output=True)
