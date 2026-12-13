"""Check made after the registered run (post hoc, not a registered test): list the K4 pairs and hits of the item-10 K4 test by code, flag K4
entries that are already in upstream K2 (inferred from the target telegrams) or give a character K1 codes otherwise,
and rerun the same score and nulls with those entries removed. Run from targets/qingwu1909/:  python3 -I item10_k4/scripts/k4_hits.py"""
import csv, random
T = 'item10_k4/'
def key(path):
    k = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f = l.rstrip('\n').split('\t'); k[f[1]] = f[0]
    return k
K1 = key(T + 'results/K1_AB.tsv'); K4 = key(T + 'freeze/K4.tsv'); K2 = key('data/K2_wu_key.tsv')
k1chars = set(K1.values())
ref = ''.join(l.strip() for l in open('data/T267_clear.txt', encoding='utf8') if not l.startswith('#'))
ref += '|' + ''.join(l.strip() for l in open('data/item8_taotai_clear.txt', encoding='utf8') if not l.startswith('#'))
ref += '|' + ''.join(l.split(' ', 1)[1].strip() for l in open(T + 'transcription/item10_settled.txt', encoding='utf8') if l.startswith('c'))
BIG = set(ref[i:i + 2] for i in range(len(ref) - 1))
def body(cat):
    import os
    path = f'transcription_B/T{cat}.tsv'; alt = path.replace('.tsv', '_as_tested.tsv')
    if os.path.exists(alt): path = alt
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows = [r for r in rows if 'struck' not in (r[6] if len(r) > 6 else '')]
    g = [r[4] for r in rows]
    i = next(k for k, r in enumerate(rows) if r[4] == '0582' or '0582' in r[5].split('/'))
    j = i + 1
    if g[j] == '1378': j += 1
    return g[j:]
def score(bodies, k4, show=False):
    pairs = hits = 0; used = {}
    for b in bodies:
        dec = [(K1.get(x), 'k1', x) if x in K1 else ((k4.get(x), 'k4', x) if x in k4 else (None, None, x)) for x in b]
        for (a, sa, xa), (c, sc, xc) in zip(dec, dec[1:]):
            if a and c and 'k4' in (sa, sc):
                pairs += 1; h = (a + c) in BIG; hits += h
                for x, s in ((xa, sa), (xc, sc)):
                    if s == 'k4': used.setdefault(x, [0, 0]); used[x][0] += 1; used[x][1] += h
                if show: print(f'   {xa}{"*" if sa=="k4" else ""} {xc}{"*" if sc=="k4" else ""} {a}{c} {"HIT" if h else ""}')
    return pairs, hits, used
def run(cats, k4, label):
    bodies = [body(c) for c in cats]
    n, h, used = score(bodies, k4); real = h / n if n else 0
    random.seed(20261211); codes = list(k4); chars = [k4[c] for c in codes]; na = []
    for _ in range(1000):
        random.shuffle(chars); d = dict(zip(codes, chars)); n2, h2, _ = score(bodies, d); na.append(h2 / n2 if n2 else 0)
    pool = sorted({x for b in bodies for x in b if x not in K1 and x not in k4 and '?' not in x}); nb = []
    for _ in range(1000):
        pick = random.sample(pool, min(len(codes), len(pool))); d = dict(zip(pick, [k4[c] for c in codes]))
        n2, h2, _ = score(bodies, d); nb.append(h2 / n2 if n2 else 0)
    print(f'{label}: K4 entries {len(k4)}, used {len(used)}; pairs {n}, hits {h}, score {real:.3f}; null (a) max {max(na):.3f}; null (b) mean {sum(nb)/len(nb):.3f}')
    return used
inK2 = {c for c in K4 if K2.get(c) == K4[c]}
dupchar = {c for c in K4 if K4[c] in k1chars}
print('K4 entries:', len(K4)); print('  identical to an upstream K2 entry (inferred from the target telegrams):', sorted((c, K4[c]) for c in inK2))
print('  giving a character K1 (A/B) already codes otherwise:', sorted((c, K4[c]) for c in dupchar))
print('pairs in the held-out bodies (* = K4 code):')
score([body(c) for c in ['7146', '7147', '7152']], K4, show=True)
used = run(['7146', '7147', '7152'], K4, 'as registered')
print('  K4 codes used (pairs, hits):', {c + K4[c] + ('[K2]' if c in inK2 else '') + ('[K1char]' if c in dupchar else ''): v for c, v in sorted(used.items())})
run(['7146', '7147', '7152'], {c: v for c, v in K4.items() if c not in inK2}, 'without the K2 entries (post hoc)')
run(['7146', '7147', '7152'], {c: v for c, v in K4.items() if c not in inK2 and c not in dupchar}, 'without K2 entries and K1-character entries (post hoc)')
