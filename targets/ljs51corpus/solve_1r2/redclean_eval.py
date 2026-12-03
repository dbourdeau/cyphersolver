"""Fair test of the cleaning (2 Dec 2026): same held-out pages, same test letters (the cleaned ones on those pages),
training on the uncleaned against the cleaned rest. Run from the main checkout."""
import os, sys, json, numpy as np
os.environ['REDREF_RAW'] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import redcnn as C
RM = set(sum(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'redref_removed.json'), encoding='utf8'))['removed'].values(), []))
bad = np.array([i in RM for i in C.ok]); pg = sorted(set(C.pages))
for off in range(4):
    ho = set(pg[off::4]); te = np.array([p in ho for p in C.pages]); tt = te & ~bad
    Xf = np.stack([C.aug(x) for x in C.X[tt]])
    for name, tr in [('uncleaned', ~te), ('cleaned', ~te & ~bad)]:
        n0 = C.train(C.X[tr], C.y[tr], 40, off)
        r = [(C.prob([n0], Xs).argmax(1) == C.y[tt]).mean() for Xs in (C.X[tt], Xf)]
        print('fold %d train %s n_train %d n_test %d: clean %.3f faded %.3f' % (off, name, tr.sum(), tt.sum(), r[0], r[1]), flush=True)
