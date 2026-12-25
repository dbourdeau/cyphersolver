"""Double keyword (Archer, BMH WS 819 p. 18: 'a double transposition cipher using two key words ... the first key giving
another cipher message, and the second converting this into plain language'): plain -> La -> Lb -> cipher, each L a
period-layout reciprocal alphabet from a dictionary word. Pipeline on given bodies:
 1. general-substitution annealing (solver.py gen, R restarts) gives K;
 2. for every layout Lb, the pairs (Lb(c), K(c)) over cipher letters occurring >= 3 times must form a partial
    involution with at most 1 conflict (else Lb is dropped);
 3. every surviving Lb is paired with every layout La consistent with those pairs (<= 1 conflict); each (La, Lb) is
    scored on the bodies by quadgrams; best reported.
Usage: python3 double.py R SEED BODY1 [BODY2 ...]"""
import sys, collections, solver, kwsearch
def layouts():
    seen = {}
    for w in open('/usr/share/dict/words'):
        w = w.strip()
        if not w.isalpha(): continue
        k = kwsearch.layout(w)
        if k and k not in seen: seen[k] = w
    return seen
LAY = None
def run(bodies, R, seed):
    global LAY
    if LAY is None: LAY = layouts()
    joint = ''.join(bodies)
    res = solver.solve(joint, 'gen', R, seed); K = res[0][1]
    cnt = collections.Counter(joint)
    conf = [c for c in cnt if cnt[c] >= 3]
    A = solver.A
    def pairs_ok(pairs):
        m = {}; bad = 0
        for x, y in pairs:
            for a, b in ((x, y), (y, x)):
                if a in m and m[a] != b: bad += 1
                m[a] = b
        return bad
    best = []
    lays = list(LAY.items())
    idx = collections.defaultdict(set)
    for i, (ka, wa) in enumerate(lays):
        for j, x in enumerate(A): idx[(x, ka[j])].add(i)
    for kb, wb in lays:
        pairs = [(kb[A.index(c)], K[A.index(c)]) for c in conf]
        if pairs_ok(pairs) > 1: continue
        sets = [idx.get((x, y), set()) for x, y in pairs]
        cand = set()
        for leave in range(-1, len(sets)):
            use = [st for j, st in enumerate(sets) if j != leave]
            if not use: continue
            inter = set.intersection(*sorted(use, key=len))
            cand |= inter
        for i in cand:
            ka, wa = lays[i]
            dec = [''.join(ka[A.index(kb[A.index(c)])] for c in b) for b in bodies]
            s = sum(solver.score(d) for d in dec) / len(joint)
            best.append((s, wa, wb, dec))
    best.sort(reverse=True)
    return res[0][0] / len(joint), best[:5]
if __name__ == '__main__':
    R, seed = int(sys.argv[1]), int(sys.argv[2])
    gs, best = run([b.upper() for b in sys.argv[3:]], R, seed)
    print('gen %.3f' % gs)
    for s, wa, wb, dec in best: print('%.3f %s %s %s' % (s, wa, wb, ' | '.join(dec)))
