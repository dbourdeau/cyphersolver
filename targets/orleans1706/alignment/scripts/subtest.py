"""Sous-test de faisabilité : UNIQUEMENT L1-L12. python3 -I subtest.py"""
import sys, os, itertools, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_lib as a

ALL = a.load_lines(range(1, 13))     # L13-L16 jamais chargées ici
assert max(ALL) == 12
folds = [(range(1, 10), range(10, 13))]                 # split principal
cv = [([i for i in ALL if i not in f], list(f)) for f in ([1,2,3],[4,5,6],[7,8,9],[10,11,12])]
splits = [("L1-9/L10-12", list(range(1, 10)), [10, 11, 12])] + [("cv%d" % k, tr, te) for k, (tr, te) in enumerate(cv)]

def run(alpha, beta, nseeds, sweeps, minsup, verbose=False):
    out = []
    for name, tr, te in splits:
        trl = {i: ALL[i] for i in tr}; tel = {i: ALL[i] for i in te}
        sc, sd, m = a.best_fit(trl, alpha, beta, range(1, nseeds + 1), sweeps)
        lex = {n: v[0] for n, v in m.lexicon(minsup).items()}
        g, pl, nc, nnj = a.evaluate(lex, tel)
        ws = []
        for w in range(1, 201):
            pl_lex = a.permuted_lexicon(lex, w)
            gw, plw, _, _ = a.evaluate(lex, tel, perm=pl_lex)
            ws.append(gw / plw if plw else 0)
        # témoins ligne décalée (cyclique dans l'apprentissage)
        ids = sorted(tr); shifted = {}
        for k, i in enumerate(ids):
            shifted[i] = (ALL[i][0], ALL[ids[(k + 1) % len(ids)]][1])
        sh = []
        for w in range(1, 11):   # 10 en sous-test
            m2 = a.Model(shifted, alpha, beta); m2.fit(1000 + w, sweeps)
            lex2 = {n: v[0] for n, v in m2.lexicon(minsup).items()}
            g2, p2, _, _ = a.evaluate(lex2, tel)
            sh.append(g2 / p2 if p2 else 0)
        M = g / pl if pl else 0
        out.append((name, M, nc, nnj, max(ws), statistics.mean(ws), max(sh), len(lex)))
    return out

if __name__ == "__main__":
    for alpha, beta, minsup in itertools.product([0.2, 1.0], [2.0], [1, 2]):
        r = run(alpha, beta, 10, 20, minsup)
        print("alpha=%s beta=%s minsup=%s" % (alpha, beta, minsup))
        for x in r:
            print("  %-12s M=%.2f cov=%d/%d  permMax=%.2f permMean=%.2f shiftMax=%.2f lex=%d" % x)
        sys.stdout.flush()
