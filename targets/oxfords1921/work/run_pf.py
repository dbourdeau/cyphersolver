"""Frozen Playfair tests (round 3). Usage: python3 run_pf.py plants | keyword | anneal | controls SEEDS..."""
import sys, random, subprocess, pf
KW = ['PORTSAID','PERSIANGULF','CUMBERLAND','SICAMORE','SYCAMORE','STEADY','EXPLAIN','WHICVALZ','RATHDOWNEY','FAWGES','FAWCES',
      'REFUND','DOUBTFUL','YOUGHAL','HONDURAS','REMOVAL','PASTURE','INTERVAL','MICHAEL']
CTX = ['OXFORDSHIRE','OXFORDSHIRES','OXFORD','OXFORDS','OXFORDSHIRELIGHTINFANTRY','LIGHTINFANTRY','OXFORDANDBUCKS','BUCKINGHAMSHIRE',
       'TIPPERARY','KILLENAULE','CAHIR','CLONMEL','MULLINAHONE','CARRICK','FETHARD','THURLES','TROOPS','GREENHOWARDS','HOWARDS',
       'IRELAND','DUBLIN','CURRAGH','BRIGADE','DIVISION','FERMOY','CORK','MUNSTER','SOUTHERN','ENGLAND','LONDON','ARMY','PLAYFAIR',
       'CHRISTMAS','DECEMBER','FEBRUARY','KING','EMPIRE','BRITANNIA','WATERFORD','CALLAN','KILKENNY','LIMERICK']
DW = [w.strip() for w in open('/usr/share/dict/words') if w.strip().isalpha()]
def msgs():
    m = {}
    for l in open('transcription.txt'):
        if l.startswith('#') or not l.strip(): continue
        lab, s = l.rstrip('\n').split('\t'); m[lab] = s
    up = lambda s: ''.join(c for c in s if c.isupper())
    O1, O4 = up(m['O1']), up(m['O4']); O2 = up(m['O2'])
    W2a = up(m['W2'])                                                     # as typed, gaps closed, 'aaa' left out (82)
    W2b = up(m['W2'].replace('aaa', '???').replace('L LBH', 'L?LBH').replace('CQL T', 'CQL?T')).replace('', '')
    W2b = ''.join(c for c in m['W2'].replace('aaa', '???').replace('L LBH', 'L?LBH').replace('CQL T', 'CQL?T') if c.isupper() or c == '?')
    if len(W2b) % 2: W2b = W2b[:-1]
    return {'O1': [O1], 'O2last': [O2[:-1]], 'O2first': [O2[1:]], 'O1+O2last': [O1, O2[:-1]], 'O1+O2first': [O1, O2[1:]],
            'O4': [O4], 'W2a': [W2a], 'W2b': [W2b]}
def kw_test(cts):
    k1 = max((pf.multi_score(pf.square(w), cts)[0], w) for w in KW + CTX)
    k2 = pf.dict_search(cts, DW)[0]
    return k1, (k2[0], k2[1])
def sa(cts, seed, restarts=40, iters=5000000, T0=10):
    o = subprocess.run(['./pfsa', 'quad.bin', str(seed), str(restarts), str(iters), str(T0)] + cts, capture_output=True, text=True).stdout
    r = sorted((l.split() for l in o.split('\n') if l), key=lambda x: -float(x[0]))
    return float(r[0][0]), r[0][1], sum(1 for x in r if x[1] == r[0][1] or abs(float(x[0]) - float(r[0][0])) < 1e-4)
if __name__ == '__main__':
    w = sys.argv[1]; M = msgs()
    if w == 'keyword':
        for k, cts in M.items():
            (s1, w1), (s2, w2) = kw_test(cts)
            print(k, 'K1 %.3f %s' % (s1, w1), '|', pf.decrypt(pf.square(w1), cts[0])[:60]); print(k, 'K2 %.3f %s' % (s2, w2), '|', pf.decrypt(pf.square(w2), cts[0])[:60])
    elif w == 'anneal':
        for k in ['O1+O2last', 'O1+O2first', 'O1', 'O4', 'W2a', 'W2b']:
            s, sq, n = sa(M[k], 11)
            print(k, '%.3f' % s, sq, 'restarts at top', n, '|', ' / '.join(pf.decrypt(sq, c) for c in M[k]), flush=True)
    elif w == 'plants':
        pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]; rng = random.Random(1211)
        words = [x for x in DW if 5 <= len(x) <= 11]
        for i, L in enumerate([80, 54]):            # keyword-square plants
            p = pf.prep(pts[i])[:L]; wd = rng.choice(words); c = pf.encrypt(pf.square(wd), p)
            (s1, w1), (s2, w2) = kw_test([c]); print('K plant', L, wd, 'found', w2, pf.square(w2) == pf.square(wd))
        for i, Ls in enumerate([(80, 44), (80, 44), (80, 44), (80,), (80,), (54,), (54,), (82,)]):
            sq = ''.join(rng.sample(pf.A25, 25)); full = pf.prep(pts[i] + pts[(i+4) % 10])
            cts, ps = [], []; pos = 0
            for L in Ls: ps.append(full[pos:pos+L]); cts.append(pf.encrypt(sq, full[pos:pos+L])); pos += L
            s, bsq, n = sa(cts, 100 + i)
            acc = sum(a == b for p_, c in zip(ps, cts) for a, b in zip(pf.decrypt(bsq, c), p_)) / sum(Ls)
            print('SA plant', Ls, 'acc %.2f' % acc, 'score %.3f' % s, 'true %.3f' % pf.multi_score(sq, cts)[0], flush=True)
    elif w == 'controls':
        k = sys.argv[2]
        for seed in sys.argv[3:]:
            l = list(''.join(M[k])); random.Random(int(seed)).shuffle(l); sh = ''.join(l)
            cts = [sh[:len(M[k][0])]] + ([sh[len(M[k][0]):]] if len(M[k]) > 1 else [])
            s, sq, n = sa(cts, int(seed)); print('null', k, seed, '%.3f' % s, flush=True)
