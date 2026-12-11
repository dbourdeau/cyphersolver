"""Test 1 (plan/PLAN.md): does frozen H1 (built from catalogue 7150 only) reproduce the upstream reading of 7153
group by group, by upstream grade (C fixed, P probable, U open)? Also: the two transcriptions of 7153 compared.
Writes results/t1_reproduce.json and results/t1_groups.tsv; prints a summary."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_h1, load_key222, load_upstream_key, upstream_body, settled_body, same_word

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
os.makedirs(OUT, exist_ok=True)
H1 = load_h1(); K222 = {c: v[0] for c, v in load_key222().items()}; UP = load_upstream_key(); body = upstream_body()


def classify(key):
    rows = []
    for i, g in enumerate(body, 1):
        rd, gr = UP.get(g, ('□', 'U'))
        h = key.get(g)
        if h is None: cl = 'not in H1'
        elif h == rd: cl = 'same'
        elif same_word(h, rd): cl = 'variant'
        else: cl = 'differs'
        rows.append((i, g, rd, gr, h or '', cl))
    return rows


def tally(rows):
    t = {}
    for gr in 'CPU':
        sub = [r for r in rows if r[3] == gr]
        cov = [r for r in sub if r[5] != 'not in H1']
        agree = [r for r in cov if r[5] in ('same', 'variant')]
        t[gr] = dict(groups=len(sub), covered=len(cov), same=sum(r[5] == 'same' for r in cov),
                     variant=sum(r[5] == 'variant' for r in cov), differs=len(cov) - len(agree),
                     agree_share=round(len(agree) / len(cov), 3) if cov else None,
                     distinct_codes_covered=len({r[1] for r in cov}),
                     distinct_codes_agree=len({r[1] for r in agree}))
    return t


rows = classify(H1)
res = {'key': 'frozen H1 (218 entries)', 'body_groups': len(body), 'by_grade': tally(rows)}
# null: H1's characters permuted over H1's codes, 1,000 times (seed fixed in the plan)
random.seed(20261209)
codes = list(H1); chars = list(H1.values()); nullC = []; nullP = []
for _ in range(1000):
    random.shuffle(chars); K = dict(zip(codes, chars)); t = tally(classify(K))
    nullC.append(t['C']['same'] + t['C']['variant']); nullP.append(t['P']['same'] + t['P']['variant'])
res['null_agree_C'] = dict(mean=round(sum(nullC) / 1000, 3), max=max(nullC))
res['null_agree_P'] = dict(mean=round(sum(nullP) / 1000, 3), max=max(nullP))
C = res['by_grade']['C']
res['pass_mark'] = 'C groups covered by H1: agreement (same or declared variant) >= 0.90 and above the null maximum'
res['verdict_C'] = 'pass' if C['covered'] and C['agree_share'] >= 0.90 and (C['same'] + C['variant']) > res['null_agree_C']['max'] else 'miss'
res['U_groups'] = [dict(n=r[0], code=r[1], upstream=r[2], H1=r[4] or None) for r in rows if r[3] == 'U']
res['disagreeing_groups'] = [dict(n=r[0], code=r[1], upstream=r[2], grade=r[3], H1=r[4]) for r in rows if r[5] == 'differs']
# secondary: the 222-code key.tsv of the package (H1 + 4 H1r codes)
rows222 = classify(K222)
res['secondary_key222'] = tally(rows222)
res['secondary_key222_extra'] = [dict(n=r[0], code=r[1], upstream=r[2], grade=r[3], key222=r[4], cls=r[5])
                                 for r, r1 in zip(rows222, rows) if r[5] != r1[5]]

# the two transcriptions of 7153: global alignment of our settled body with the upstream body (match = same code)
ours = settled_body('7153')
A = [v if v else ('?' + (r['B'] or '') + '/' + (r['D'] or '')) for v, r in ours]
B = body
n, m = len(A), len(B)
S = [[0] * (m + 1) for _ in range(n + 1)]; T = [[''] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1): S[i][0] = -i; T[i][0] = 'u'
for j in range(1, m + 1): S[0][j] = -j; T[0][j] = 'l'


def sc(a, b):
    if a == b: return 2
    if a.startswith('?') and b in a: return 1
    return -1 if sum(x != y for x, y in zip(a[-4:], b)) <= 1 else -2


for i in range(1, n + 1):
    for j in range(1, m + 1):
        c = [(S[i - 1][j - 1] + sc(A[i - 1], B[j - 1]), 'd'), (S[i - 1][j] - 2, 'u'), (S[i][j - 1] - 2, 'l')]
        S[i][j], T[i][j] = max(c)
i, j = n, m; al = []
while i or j:
    t = T[i][j]
    if t == 'd': al.append((A[i - 1], B[j - 1])); i -= 1; j -= 1
    elif t == 'u': al.append((A[i - 1], '-')); i -= 1
    else: al.append(('-', B[j - 1])); j -= 1
al.reverse()
cmp = {'identical': 0, 'ours unsettled': 0, 'differ': 0, 'only ours': 0, 'only upstream': 0}
diffs = []
for a, b in al:
    if a == b: cmp['identical'] += 1
    elif a == '-': cmp['only upstream'] += 1; diffs.append((a, b))
    elif b == '-': cmp['only ours'] += 1; diffs.append((a, b))
    elif a.startswith('?'): cmp['ours unsettled'] += 1; diffs.append((a, b))
    else: cmp['differ'] += 1; diffs.append((a, b))
res['transcriptions'] = dict(ours_body=len(A), upstream_body=len(B), **cmp,
                             differences=[dict(ours=a, upstream=b, upstream_value=UP.get(b, ('', ''))[0],
                                               H1_ours=H1.get(a, ''), H1_upstream=H1.get(b, '')) for a, b in diffs])

json.dump(res, open(os.path.join(OUT, 't1_reproduce.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, 't1_groups.tsv'), 'w', encoding='utf8') as f:
    f.write('n\tcode\tupstream\tgrade\tH1\tclass\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print(json.dumps({k: res[k] for k in ('by_grade', 'null_agree_C', 'null_agree_P', 'verdict_C')}, ensure_ascii=False))
print('U groups:', res['U_groups'])
print('disagreeing:', res['disagreeing_groups'])
print('key222 changes:', res['secondary_key222_extra'])
print('transcriptions:', {k: v for k, v in res['transcriptions'].items() if k != 'differences'})
for d in res['transcriptions']['differences']: print('  ', d)
