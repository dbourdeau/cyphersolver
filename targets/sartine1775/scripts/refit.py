"""Boundary review of a key against the two witnessed pairs.
Objective: total Levenshtein distance between the decode of each paragraph (key values concatenated, nulls empty,
unknown groups empty) and the period French of that paragraph. Moves: change one group's value by adding/removing a
letter at either end, or shift one letter across the boundary of two groups that stand next to each other in a pair.
A move is kept only if it lowers the total distance. Greedy until no move helps. Prints every change with the
distance gain. Usage: python3 -I refit.py key.tsv cipher1774 french1774 cipher0814 french0814 out_key.tsv"""
import sys, re, unicodedata
import numpy as np
def normf(s):
    s = re.sub(r'^#.*$', '', s, flags=re.M); s = re.sub(r'\s+#.*$', '', s, flags=re.M)
    s = re.sub(r'^f\d+[rv]\.\d+ ', '', s, flags=re.M)
    s = re.sub(r'\[struck:[^\]]*\]', '', s); s = re.sub(r'\[interl\.: *([^\]]*)\]', r'\1', s); s = s.replace('[..]', '')
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s.lower().replace('&', 'et'))
def cipher_lines(p):
    out = []
    for l in open(p):
        if l.startswith('#') or not l.strip() or l.startswith('CLEAR'): continue
        parts = l.split('  #')[0].split()
        out.append((parts[0], [g.split('{')[0].split('_')[0] for g in parts[1:] if '{struck}' not in g]))
    return out
def french_lines(p):
    out = []
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, _, rest = l.partition(' '); out.append((lab, rest))
    return out
CST = ['f153r.1', 'f153v.17', 'f154v.16', 'f155v.2', 'f155v.12', 'f156r.12', 'f156v.8', 'f157r.10']
PST = ['f158r.1', 'f158r.15', 'f158v.7', 'f158v.20', 'f158v.27', 'f159r.8', 'f159r.17', 'f159r.29']
def chunks(c74, f74, c08, f08):
    ch = [('1774', sum((g for _, g in cipher_lines(c74)), []), normf(open(f74, encoding='utf-8').read()))]
    C, P = cipher_lines(c08), french_lines(f08)
    ci = [[i for i, (l, _) in enumerate(C) if l == s][0] for s in CST] + [len(C)]
    pi = [[i for i, (l, _) in enumerate(P) if l == s][0] for s in PST] + [len(P)]
    for k in range(8):
        ch.append((f'0814P{k+1}', sum((g for _, g in C[ci[k]:ci[k+1]]), []), normf('\n'.join(r for _, r in P[pi[k]:pi[k+1]]))))
    return ch
def lev(a, b):
    if not a: return len(b)
    if not b: return len(a)
    bb = np.frombuffer(b.encode(), dtype=np.uint8); idx = np.arange(len(b) + 1)
    prev = idx.copy()
    for i, ca in enumerate(a.encode(), 1):
        sub = prev[:-1] + (bb != ca)
        cur = np.empty_like(prev); cur[0] = i
        cur[1:] = np.minimum(sub, prev[1:] + 1)
        cur = np.minimum.accumulate(cur - idx) + idx
        prev = cur
    return int(prev[-1])
def load_key(p):
    k = {}
    for l in open(p):
        if l.startswith('#') or not l.strip(): continue
        g, v = l.rstrip('\n').split('\t')[:2]; k[g] = '' if v == '0' else v
    return k
if __name__ == '__main__':
    key = load_key(sys.argv[1]); CH = chunks(*sys.argv[2:6])
    dec = lambda toks: ''.join(key.get(g, '') for g in toks)
    where = {}
    for n, (_, toks, _) in enumerate(CH):
        for g in toks: where.setdefault(g, set()).add(n)
    D = [lev(dec(t), f) for _, t, f in CH]
    print('start distance', sum(D), [(c[0], d, len(c[2])) for c, d in zip(CH, D)])
    adj = set()
    for _, toks, _ in CH:
        for a, b in zip(toks, toks[1:]):
            if a in key and b in key and a != b: adj.add((a, b))
    letters = 'abcdefghijklmnopqrstuvwxyz'
    def trial(changes):
        old = {g: key[g] for g in changes}
        for g, v in changes.items(): key[g] = v
        ns = set().union(*(where.get(g, set()) for g in changes))
        newD = {n: lev(dec(CH[n][1]), CH[n][2]) for n in ns}
        gain = sum(D[n] - newD[n] for n in ns)
        for g, v in old.items(): key[g] = v
        return gain, newD
    log = []; improved = True; rnd = 0
    while improved and rnd < 8:
        improved = False; rnd += 1
        for a, b in sorted(adj):
            va, vb = key[a], key[b]
            cands = []
            if va: cands.append({a: va[:-1], b: va[-1] + vb})
            if vb: cands.append({a: va + vb[0], b: vb[1:]})
            for ch in cands:
                gain, newD = trial(ch)
                if gain > 0:
                    log.append((rnd, 'shift', {g: (key[g], v) for g, v in ch.items()}, gain))
                    for g, v in ch.items(): key[g] = v
                    for n, d in newD.items(): D[n] = d
                    improved = True; break
        for g in sorted(key, key=lambda x: (len(x), x)):
            if g not in where: continue
            v = key[g]; cands = [v[1:], v[:-1]] if v else []
            cands += [c + v for c in letters] + [v + c for c in letters]
            best = None
            for c in cands:
                gain, newD = trial({g: c})
                if gain > 0 and (best is None or gain > best[0]): best = (gain, c, newD)
            if best:
                log.append((rnd, 'edit', {g: (v, best[1])}, best[0]))
                key[g] = best[1]
                for n, d in best[2].items(): D[n] = d
                improved = True
    print('end distance', sum(D))
    for r in log: print(*r)
    with open(sys.argv[6], 'w') as fo:
        fo.write('# key after boundary review against both pairs (refit.py)\n')
        for g in sorted(key, key=lambda x: int(re.sub(r'\D', '0', x) or 0)): fo.write(f'{g}\t{key[g] or "0"}\n')
