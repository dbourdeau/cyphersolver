"""Test 3 (plan/PLAN.md): do the upstream codes that H1 lacks, added to frozen H1, raise the decoded share of 7144,
7145 and 7148, and are the new adjacent pairs real Chinese more often than chance?

Keys: H1 (frozen); E_C = H1 + upstream grade C codes not in H1; E = H1 + upstream grade C and P codes not in H1.
Upstream U codes are not used. On the five codes in both keys, H1's value is kept (no change after the fact).
Input: our settled transcriptions (readers B and D, A on disputes); body = groups after 3163; unsettled groups count
as undecoded. Measure: new pairs = adjacent decoded pairs under E with at least one code from the upstream additions;
a hit = the pair is a bigram of the reference set frozen for the H1 test. Primary: pooled over 7144, 7145, 7148.
Null: the added codes' values permuted among the added codes (H1 fixed), 1,000 times, seed 20261209.
Pass: pooled hits above the null 99th percentile and at least 3 hits; undecided if fewer than 10 pooled new pairs.
7153 is reported for reference only (the upstream key was built on it).
Writes results/t3_extend.json and results/t3_decodes.txt."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_h1, load_upstream_key, settled_body, ref_bigrams

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
os.makedirs(OUT, exist_ok=True)
H1 = load_h1(); UP = load_upstream_key(); BIG = ref_bigrams()
addC = {c: v[0] for c, v in UP.items() if v[1] == 'C' and c not in H1}
addCP = {c: v[0] for c, v in UP.items() if v[1] in 'CP' and c not in H1}
E_C = dict(H1, **addC); E = dict(H1, **addCP)
CATS = ['7144', '7145', '7148']


def newpairs(codes, key, added):
    d = [key.get(c) for c in codes]
    pr = [(codes[i], codes[i + 1]) for i in range(len(codes) - 1) if d[i] and d[i + 1] and (codes[i] in added or codes[i + 1] in added)]
    hits = sum(1 for a, b in pr if key[a] + key[b] in BIG)
    return pr, hits


res = {'added_C': len(addC), 'added_CP': len(addCP), 'telegrams': {}}
bodies = {cat: [v for v, r in settled_body(cat)] for cat in CATS + ['7153']}
dec = []
for cat in CATS + ['7153']:
    b = bodies[cat]; n = len(b)
    cov = {name: sum(1 for c in b if c in K) for name, K in (('H1', H1), ('E_C', E_C), ('E', E))}
    pr, hits = newpairs(b, E, addCP)
    used = sorted({c for c in b if c in addCP})
    res['telegrams'][cat] = dict(body=n, settled=sum(1 for c in b if c), decoded=cov,
                                 share={k: round(v / n, 3) for k, v in cov.items()},
                                 added_codes_used=[f'{c} {addCP[c]} {UP[c][1]}' for c in used],
                                 new_pairs=len(pr), new_pair_hits=hits,
                                 hit_pairs=[E[a] + E[c] for a, c in pr if E[a] + E[c] in BIG],
                                 reference_only=(cat == '7153'))
    s = ''.join((('[' + E[c] + ']') if c in addCP else E[c]) if c in E else '·' for c in b)
    dec.append(f'{cat} (E decode; [x] = upstream addition, · = undecoded or unsettled):\n{s}\n')
P = sum(res['telegrams'][c]['new_pairs'] for c in CATS); Hh = sum(res['telegrams'][c]['new_pair_hits'] for c in CATS)
rnd = random.Random(20261209); codes = list(addCP); vals = [addCP[c] for c in codes]; nulls = []
for _ in range(1000):
    rnd.shuffle(vals); K = dict(H1, **dict(zip(codes, vals)))
    nulls.append(sum(newpairs(bodies[c], K, addCP)[1] for c in CATS))
nulls.sort()
res['pooled'] = dict(new_pairs=P, hits=Hh, null_mean=round(sum(nulls) / 1000, 3), null_p99=nulls[989], null_max=nulls[-1],
                     p=(sum(x >= Hh for x in nulls) + 1) / 1001)
res['verdict'] = ('undecided (fewer than 10 new pairs)' if P < 10 else
                  'pass' if (Hh > nulls[989] and Hh >= 3) else 'miss')
json.dump(res, open(os.path.join(OUT, 't3_extend.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
open(os.path.join(OUT, 't3_decodes.txt'), 'w', encoding='utf8').write('\n'.join(dec))
print(json.dumps(res, ensure_ascii=False, indent=1))
print('\n'.join(dec))
