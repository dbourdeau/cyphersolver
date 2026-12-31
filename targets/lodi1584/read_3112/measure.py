"""Decode the frozen sign transcription with the period key sheet and compare it, once, with the period
interlinear gloss on the held-out pages (3 and 4). Usage: measure.py heldout | dev | decode"""
import sys, os, re, random, unicodedata
D = os.path.dirname(os.path.abspath(__file__)) + '/'
def key():
    K = {}
    for l in open(D + 'key_sheet.tsv', encoding='utf8').read().splitlines()[1:]:
        c, s, v = l.split('\t'); K[s] = (c, v)
    return K
def table(f):
    T = {}
    for l in open(D + f, encoding='utf8').read().splitlines():
        if l.strip() and not l.startswith('#'):
            a, b = l.split('\t', 1); T[a] = b.strip()
    return T
def dec(toks, K):
    out = []
    for t in toks:
        c, v = K.get(t, ('?', ''))
        if c == 'operator':
            if v == '<double>' and out: out.append(out[-1])
            elif v == '<cancel>' and out: out.pop()
        elif c == '?': out.append('*' if t == '??' else '')
        else: out.append(v.split('|')[-1])
    return ''.join(out)
AB = [('s.s.d', 'susanctidad'), ('ingh.ra', 'yngalatierra'), ('ing.ra', 'yngalatierra')]
def norm(s):
    s = s.lower()
    for a, b in AB: s = s.replace(a, b)
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if c.isalpha() or c == '*')
    return s.replace('y', 'i').replace('j', 'i').replace('v', 'u')
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
def score(L, T, G, K):
    e = n = 0
    for l in L:
        t = T[l].split()
        if l == '04-08': t = t[:10]          # the gloss stops after "de novembre"
        if l == '03-06': t = [x for x in t if x != 'N69']   # not glossed
        a, b = norm(dec(t, K)), norm(G[l]); e += lev(a, b); n += max(len(a), len(b))
    return 1 - e / n, n
def shuffled(K, rng):
    S = dict(K)
    for c in ('letter', 'word', 'name'):
        ks = [k for k in K if K[k][0] == c]; vs = [K[k] for k in ks]; rng.shuffle(vs); S.update(zip(ks, vs))
    return S
def main(m):
    K, T = key(), table('transcription.tsv')
    if m == 'decode':
        for l in T: print(l + '\t' + dec(T[l].split(), K))
        return
    G = table('gloss.tsv'); skip = {'04-09', '01-03', '01-04'}
    L = [l for l in T if l in G and l not in skip and G[l] != '-' and (l[:2] in ('03', '04')) == (m == 'heldout')]
    s, n = score(L, T, G, K); rng = random.Random(15841115)
    c = sorted(score(L, T, G, shuffled(K, rng))[0] for _ in range(200))
    print(f'{m}: lines={len(L)} chars={n} agreement={s:.4f} best_of_200={c[-1]:.4f} median={c[100]:.4f} margin={s-c[-1]:.4f} pass={s >= .85 and s >= c[-1] + .30}')
    for l in L:
        t = T[l].split(); t = t[:10] if l == '04-08' else [x for x in t if x != 'N69'] if l == '03-06' else t
        a, b = norm(dec(t, K)), norm(G[l]); print(f'{l}\t{lev(a, b)}\t{a}\t{b}')
if __name__ == '__main__': main(sys.argv[1])
