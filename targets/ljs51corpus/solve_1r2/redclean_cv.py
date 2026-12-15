"""Cleaning the red reference set (2 Dec 2026): 5-fold cross-validated predictions for every reference letter, to flag
cuts whose label the classifier does not find, and numbered contact sheets by letter for checking by eye.
Run from the main checkout: python .../redclean_cv.py <outdir>"""
import sys, numpy as np, cv2, json
sys.path.insert(0, __file__.rsplit('redclean_cv.py', 1)[0])
import redcnn as C
out = sys.argv[1]
n = len(C.X); rng = np.random.RandomState(0); fold = rng.permutation(n) % 5; P = np.zeros((n, len(C.cls)), np.float32)
for f in range(5):
    net = C.train(C.X[fold != f], C.y[fold != f], 40, f); P[fold == f] = C.prob([net], C.X[fold == f]); print('fold', f, flush=True)
np.savez(out + '/cv.npz', P=P, ok=np.array(C.ok))
top = P.argmax(1); print('cv top1 %.3f' % (top == C.y).mean())
rows = [dict(i=int(C.ok[k]), lab=C.cls[C.y[k]], p=float(P[k, C.y[k]]), top=C.cls[top[k]], ptop=float(P[k, top[k]])) for k in range(n)]
json.dump(rows, open(out + '/cv.json', 'w', encoding='utf8'), ensure_ascii=False)
