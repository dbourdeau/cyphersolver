"""Vienna 1808-1809 (issue #3908) against Vienna 1796-1798 (key.tsv, table v4). Rules: PROTOCOL.md, steps 1-4, 7, 8.

python compare_vienna.py ../key_v4.tsv issue3908_key.tsv    (standard library only; about a minute)
"""
import collections, csv, itertools, random, re, sys, unicodedata
def norm(s):   # same rule as validation/src/pairs-2312/hae.py
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z').replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return s.replace('ii', 'i')
K = {}
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    m = re.fullmatch(r'(\d+)([-"°+]?)', p[0])
    if m and len(p) > 2 and p[2] in ('sure', 'probable') and norm(p[1]): K[m[2], int(m[1])] = (norm(p[1]), p[2], p[1])
R = [(r['mark'], int(r['number']), r['value'], r['flag']) for r in csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t', quoting=3)]
MARKS = list(dict.fromkeys(r[0] for r in R)); TAB = ['', '-', '"', '°', '+']
odd, even = range(0, len(R), 2), range(1, len(R), 2)
def match(v):
    c = collections.Counter()
    for i in odd:
        for t in TAB:
            if K.get((t, R[i][1]), ('',))[0] == v[i]: c[R[i][0], t] += 1
    out = {}
    for m in MARKS:
        o = sorted(((c[m, t], t) for t in TAB), reverse=True)
        if o[0][0] > o[1][0]: out[m] = o[0][1]
    return out, c
def test(v):
    mt, _ = match(v)
    s = [i for i in even if R[i][0] in mt and (mt[R[i][0]], R[i][1]) in K]
    return sum(K[mt[R[i][0]], R[i][1]][0] == v[i] for i in s), len(s)
val = [norm(r[2]) for r in R]
mt, c = match(val)
print('table v4:', len(K), 'values with letters (sure', sum(x[1] == 'sure' for x in K.values()), ')')
print('marks matched on the odd half:', {m: (repr(mt[m]) if m in mt else None, [c[m, t] for t in TAB]) for m in MARKS}, 'columns', TAB)
e, n = test(val); rnd = random.Random(3908); w = val[:]; q = []
for _ in range(10000): rnd.shuffle(w); q.append(test(w)[0])
print(f'even half: {e} equal of {n} shared codes; 10,000 shuffles: mean {sum(q)/len(q):.2f}, max {max(q)}')
print('SAME CODE' if e >= 10 and 2 * e >= n and e > max(q) else 'NOT SHOWN')
print('\nall rows, same matching'); t = collections.Counter(); lines = []
for (m, num, v, f), x in zip(R, val):
    k = K.get((mt[m], num)) if m in mt else None
    st = 'mark not matched' if m not in mt else 'absent' if not k else ('equal' if k[0] == x else 'different') + ' ' + k[1]
    t[st] += 1; lines.append((m, num, (str(num) + mt[m]) if m in mt else '', v, f, k[2] if k else '', st))
for k, v in sorted(t.items()): print(f'  {k}: {v}')
for l in lines:
    if l[-1].startswith('different'): print('   ', *l, sep=' | ')
if len(sys.argv) > 3:
    with open(sys.argv[3], 'w', encoding='utf-8') as fo:
        fo.write('issue_mark\tnumber\tcode_here\tissue_value\tissue_flag\tv4_value\tresult\n')
        fo.writelines('\t'.join(map(str, l)) + '\n' for l in lines)
have = {(mt[r[0]], r[1]) for r in R if r[0] in mt}
for s in ('sure', 'probable'): print(f'v4 {s} values for codes the issue does not have:', sum(1 for k, x in K.items() if x[1] == s and k not in have and k[0] in mt.values()))
ser = [[(n, x[0]) for (t, n), x in K.items() if t == tt and x[1] == 'sure'] for tt in TAB]
def cnt(ser):
    d = []
    for s in ser:
        by = collections.defaultdict(list)
        for n, v in s: by[v].append(n)
        for ns in by.values(): d += [abs(a - b) for a, b in itertools.combinations(ns, 2)]
    return {L: sum(x % L == 0 for x in d) for L in range(60, 91)}, len(d)
o, nd = cnt(ser); z = []
for _ in range(2000):
    s2 = []
    for s in ser: vs = [v for _, v in s]; rnd.shuffle(vs); s2.append([(n, v) for (n, _), v in zip(s, vs)])
    z.append(max(cnt(s2)[0].values()))
print(f'same-word pairs in v4 (sure): {nd}; at multiples of 76: {o[76]}; best lengths {sorted(o.items(), key=lambda x: -x[1])[:5]}; best of any length in 2,000 shuffles: max {max(z)}')
