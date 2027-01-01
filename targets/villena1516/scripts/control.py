"""control.py : enciphers held-out letters of the time word for word, damages some tokens, and solves the result with no crib.

control.py [text] [split|joined] [length] [share of damaged tokens] [chains] [sweeps]
    control.py secre split 4900 .08 6 150      letters of the secretaries of Cisneros
    control.py correspon split 4900 .08 6 150  letters of Gómez de Fuensalida"""
import sys, json, random, collections, time, concurrent.futures as cf
import numpy as np

def make(doc, kind, n, noise, seed=1):
    from wsolve import LM
    H = json.load(open(f'{LM}/holdout.json', encoding='utf-8')); key = [k for k in H if doc in k][0]
    pt = H[key][kind][:n]; rng = random.Random(seed); code = {}; ct = []
    for i, w in enumerate(pt):
        if w == '<name>': ct.append('<SYM>'); continue
        if w not in code: code[w] = f'c{len(code)}'
        ct.append(code[w] if rng.random() > noise else f'bad{i}')
    return pt, ct, {v: k for k, v in code.items()}

def run(a):
    from wsolve import Model, Problem
    doc, kind, n, noise, seed, sweeps, kw = a
    M = Model(); pt, ct, truth = make(doc, kind, n, noise); P = Problem(ct, M)
    if seed == 0: P.solve(0, sweeps=2)
    t = time.time(); sc, tab = P.solve(seed, sweeps=sweeps, **kw); dt = time.time() - t
    free = [x for x in P.types if P.free[P.tid[x]]]
    inv = {x: truth[x] if truth[x] in M.idx else '<unk>' for x in free}
    ok = [x for x in free if tab[x] == truth[x]]
    tok = sum(P.cnt[x] for x in ok); tot = sum(P.cnt[x] for x in free)
    top = [x for x in free[:40]]
    return seed, sc, P.score(inv), tok / tot, tok / len(ct), sum(x in ok for x in top), len(ok), len(free), dt, [(P.cnt[x], truth[x], tab[x]) for x in free[:60]]

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    A = sys.argv[1:] + [None] * 6
    doc, kind, n, noise, ch, sw = A[0] or 'secre', A[1] or 'split', int(A[2] or 4000), float(A[3] or .08), int(A[4] or 6), int(A[5] or 200)
    kw = json.loads(A[6]) if len(sys.argv) > 7 else {}
    t = time.time(); print('control', doc, kind, n, 'noise', noise, 'sweeps', sw, kw)
    with cf.ProcessPoolExecutor(min(ch, 6)) as ex:
        res = sorted(ex.map(run, [(doc, kind, n, noise, s, sw, kw) for s in range(ch)]), key=lambda r: -r[1])
    for r in res: print(f'seed {r[0]} score {r[1]:.0f} (true table {r[2]:.0f})  tokens right {r[3]:.1%} of solvable, {r[4]:.1%} of all; top-40 types {r[5]}/40; types {r[6]}/{r[7]}; {r[8]:.0f} s')
    print(' '.join(f'{c}:{a}' + ('' if a == b else f'→{b}!') for c, a, b in res[0][9]))
    print(round(time.time() - t), 's')
