import re, collections, math, sys, pickle, os
sys.path.insert(0, '.')
from metre import bare
C = 'C:/Users/dbour/cypher/lang/corpora/ar-classical-poetry.txt'
P = 'lm_bare.pkl'
if os.path.exists(P): uni, big = pickle.load(open(P, 'rb'))
else:
    uni = collections.Counter(); big = collections.Counter()
    for l in open(C, encoding='utf8'):
        ws = [w for w in (bare(x) for x in l.split()) if w]
        uni.update(ws)
        for a, b in zip(ws, ws[1:]): big[a, b] += 1
    big = collections.Counter({k: v for k, v in big.items() if v >= 1})
    pickle.dump((uni, big), open(P, 'wb'))
def decode(slots, top=12, minf=3, K=300):
    cands = [[w for w in uni if re.fullmatch(s, w) and uni[w] >= minf] for s in slots]
    beam = [(0.0, [])]
    for c in cands:
        new = []
        for sc, ws in beam:
            for w in c:
                b = big.get((ws[-1], w), 0) if ws else 0
                new.append((sc + 0.4 * math.log(uni[w]) + 3.0 * math.log(1 + b), ws + [w]))
        new.sort(key=lambda t: -t[0]); beam = new[:K]
        if not beam: return []
    return beam[:top]
if __name__ == '__main__':
    import json
    for name, slots in json.load(open(sys.argv[1], encoding='utf8')).items():
        print('==', name)
        for sc, ws in decode(slots): print('  %.1f  %s' % (sc, ' '.join(ws)))
