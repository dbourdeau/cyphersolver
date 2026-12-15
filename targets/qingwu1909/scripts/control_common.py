"""Check 5 control (plan/PLAN.md): does a key that maps common codes to common characters pass the test-1 measure?
Run from a copy of the package target folder. usage, from this folder: python3 scripts/control_common.py 7146 7147 7142 7152 7151 (writes data/control_common.txt)"""
import sys, os, random, collections, json
pass
K = {}
for l in open('frozen/K1_wu_key.tsv', encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f = l.rstrip('\n').split('\t')
    if f[2] in ('A', 'B'): K[f[1]] = f[0]
clear = ''.join(l.strip() for l in open('data/T267_clear.txt', encoding='utf8') if not l.startswith('#'))
BIG = set(clear[i:i+2] for i in range(len(clear)-1))
cf = collections.Counter(clear)
def body(path):
    alt = path.replace('.tsv', '_as_tested.tsv')
    if os.path.exists(alt): path = alt
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows = [r for r in rows if 'struck' not in (r[6] if len(r) > 6 else '')]
    g = [r[4] for r in rows]
    i = next(k for k, r in enumerate(rows) if r[4] == '0582' or '0582' in r[5].split('/'))
    j = i + 1
    if g[j] == '1378': j += 1
    return g[j:]
def coh(groups, key):
    dec = [key.get(x) for x in groups]
    pairs = [(a, b) for a, b in zip(dec, dec[1:]) if a and b]
    return (sum(1 for a, b in pairs if a + b in BIG) / len(pairs)) if pairs else 0.0, len(pairs)
codes = sorted(K)
chars_by_freq = sorted(set(K.values()), key=lambda c: (-cf[c], c))
out = {}
for cat in sys.argv[1:]:
    b = body(f'transcription_B/T{cat}.tsv')
    real, npairs = coh(b, K)
    # C1 rank key
    tf = collections.Counter(x for x in b if x in K)
    ranked = sorted(codes, key=lambda c: (-tf[c], c))
    C1 = dict(zip(ranked, chars_by_freq))
    c1, _ = coh(b, C1)
    # C2 banded shuffles: entries sorted by 267 frequency of their char, bands of 10, chars permuted within band
    ents = sorted(K.items(), key=lambda kv: (-cf[kv[1]], kv[1], kv[0]))
    rnd = random.Random(20261209); vals = []
    for _ in range(1000):
        NK = {}
        for s in range(0, len(ents), 10):
            band = ents[s:s+10]; ch = [v for _, v in band]; rnd.shuffle(ch)
            for (c, _), v in zip(band, ch): NK[c] = v
        vals.append(coh(b, NK)[0])
    out[cat] = dict(pairs=npairs, real=round(real, 3), C1_rank=round(c1, 3), C2_mean=round(sum(vals)/len(vals), 3),
                    C2_max=round(max(vals), 3), C2_share_ge_real=sum(v >= real for v in vals)/1000)
    print(cat, json.dumps(out[cat]))
open('data/control_common.txt', 'w', encoding='utf8').write(''.join(f'{c} {json.dumps(v)}\n' for c, v in out.items()))
