"""Common-codes control on the registered H1 measure (plan/PLAN.md (d)). Run from the target folder:
python3 scripts/control_common_hong.py  (writes data/control_common_hong.txt)"""
import random, json, collections
K = {}
for l in open('frozen/H1_hong_key.tsv', encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f = l.rstrip('\n').split('\t'); K[f[1]] = f[0]
ref = ''
for p in ['data/sheng7150_printed.txt', 'data/T267_clear.txt', 'data/item8_taotai_clear.txt', 'data/ref_item121_clear.txt']:
    ref += '|' + ''.join(l.strip() for l in open(p, encoding='utf8') if not l.startswith('#'))
BIG = set(ref[i:i+2] for i in range(len(ref)-1)); cf = collections.Counter(ref)
def body(cat):
    rows = [l.rstrip('\n').split('\t') for l in open(f'transcription_B/T{cat}.tsv', encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows = [r for r in rows if 'struck' not in (r[6] if len(r) > 6 else '') or 'possibly' in (r[6] if len(r) > 6 else '')]
    i = next(k for k, r in enumerate(rows) if r[4] == '3163' or '3163' in r[5].split('/'))
    return [r[4] for r in rows[i+1:]]
def coh(b, key):
    d = [key.get(x) for x in b]; pr = [(a, c) for a, c in zip(d, d[1:]) if a and c]
    return (sum(1 for a, c in pr if a + c in BIG) / len(pr)) if pr else 0.0
codes = sorted(K); chars = sorted(set(K.values()), key=lambda c: (-cf[c], c))
ents = sorted(K.items(), key=lambda kv: (-cf[kv[1]], kv[1], kv[0]))
out = []
for cat in ['7144', '7145', '7148', '7153']:
    b = body(cat); real = coh(b, K)
    tf = collections.Counter(x for x in b if x in K)
    C1 = dict(zip(sorted(codes, key=lambda c: (-tf[c], c)), chars))
    rnd = random.Random(20261209); vals = []
    for _ in range(1000):
        NK = {}
        for s in range(0, len(ents), 10):
            band = ents[s:s+10]; ch = [v for _, v in band]; rnd.shuffle(ch)
            for (c, _), v in zip(band, ch): NK[c] = v
        vals.append(coh(b, NK))
    r = dict(real=round(real, 3), C1_rank=round(coh(b, C1), 3), C2_mean=round(sum(vals)/1000, 3), C2_max=round(max(vals), 3),
             C2_share_ge_real=sum(v >= real for v in vals)/1000)
    out.append(f'{cat} {json.dumps(r)}')
open('data/control_common_hong.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n'); print('\n'.join(out))
