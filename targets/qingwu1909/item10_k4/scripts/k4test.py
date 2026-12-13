"""k4test.py: the held-out test of K4 as pre-registered in freeze/PREREG_K4_item10.md (run from the qing folder).
Inputs: ../upstream/targets/qingwu1909 (transcription_B, frozen/K1, data), work/K1_AB.tsv, freeze/K4.tsv, item 10 settled."""
import random, sys
U = '../upstream/targets/qingwu1909/'
def key(path):
    k = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f = l.rstrip('\n').split('\t'); k[f[1]] = f[0]
    return k
K1 = key('work/K1_AB.tsv'); K4 = key('freeze/K4.tsv')
ref = ''.join(l.strip() for l in open(U + 'data/T267_clear.txt', encoding='utf8') if not l.startswith('#'))
ref += '|' + ''.join(l.strip() for l in open(U + 'data/item8_taotai_clear.txt', encoding='utf8') if not l.startswith('#'))
ref += '|' + ''.join(l.split(' ', 1)[1].strip() for l in open('settled/item10_settled.txt', encoding='utf8') if l.startswith('c'))
BIG = set(ref[i:i + 2] for i in range(len(ref) - 1))
def body(cat):
    import os
    path = U + f'transcription_B/T{cat}.tsv'
    alt = path.replace('.tsv', '_as_tested.tsv')
    if os.path.exists(alt): path = alt
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows = [r for r in rows if 'struck' not in (r[6] if len(r) > 6 else '')]
    g = [r[4] for r in rows]
    i = next(k for k, r in enumerate(rows) if r[4] == '0582' or '0582' in r[5].split('/'))
    j = i + 1
    if g[j] == '1378': j += 1
    return g[j:]
def score(bodies, k4):
    pairs = hits = 0
    for b in bodies:
        dec = [(K1.get(x), 'k1') if x in K1 else ((k4.get(x), 'k4') if x in k4 else (None, None)) for x in b]
        for (a, sa), (c, sc) in zip(dec, dec[1:]):
            if a and c and 'k4' in (sa, sc):
                pairs += 1; hits += (a + c) in BIG
    return pairs, hits
def run(cats, label):
    bodies = [body(c) for c in cats]
    n, h = score(bodies, K4); real = h / n if n else 0
    random.seed(20261211)
    codes = list(K4); chars = [K4[c] for c in codes]
    na = []
    for _ in range(1000):
        random.shuffle(chars); d = dict(zip(codes, chars)); n2, h2 = score(bodies, d); na.append(h2 / n2 if n2 else 0)
    pool = sorted({x for b in bodies for x in b if x not in K1 and x not in K4 and '?' not in x})
    nb = []
    for _ in range(1000):
        pick = random.sample(pool, min(len(codes), len(pool))); d = dict(zip(pick, [K4[c] for c in codes]))
        n2, h2 = score(bodies, d); nb.append(h2 / n2 if n2 else 0)
    mb = sum(nb) / len(nb)
    verdict = 'UNDECIDED (fewer than 15 K4 pairs)' if n < 15 else ('PASS' if real >= max(na) and real >= 3 * mb else 'MISS')
    print(f'{label}: K4 pairs {n}, hits {h}, score {real:.3f}; null (a) max {max(na):.3f} mean {sum(na)/len(na):.3f}; null (b) mean {mb:.3f} max {max(nb):.3f}; {verdict}')
run(['7146', '7147', '7152'], 'held-out 7146+7147+7152 (pooled)')
for c in ['7146', '7147', '7152']: run([c], f'  {c} alone (reported)')
run(['7151'], '7151 (reported separately)')
