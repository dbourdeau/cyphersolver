"""Pre-registered test of the AB-BA page-pair law (PREREG_ABBA.md). Run: python3 -I abba_test.py"""
import csv, json, os, random, hashlib
H = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(H, '..', 'wt', 'targets', 'qingwu1909')
def rows(p):
    L = [l for l in open(p, encoding='utf8') if not l.startswith('#') and l.strip()]
    return list(csv.DictReader(L, delimiter='\t'))
d = json.load(open(os.path.join(T, 'data', 'ctc_unihan.json'), encoding='utf8'))
INV = {}
for tab in ('tw', 'ml'):
    for c, chs in sorted(d[tab].items()):
        for ch in chs: INV.setdefault(ch, int(c))
K1 = [(r['code'], r['char']) for r in rows(os.path.join(T, 'frozen', 'K1_wu_key.tsv')) if r['grade'] in ('A', 'B')]
k1codes = {c for c, _ in K1}
K3 = [(r['code'], r['char']) for r in rows(os.path.join(T, 'data', 'K3_wu_key.tsv'))]
Y = [(r['code'], r['char']) for r in rows(os.path.join(T, 'yao_2026-12-14', 'wu_2190_key.tsv')) if r['basis'] == 'item8_parallel']
k3codes = {c for c, _ in K3}
E1 = [(c, ch) for c, ch in K3 if c not in k1codes and ch in INV]
E2 = [(c, ch) for c, ch in Y if c not in k1codes and c not in k3codes and ch in INV]
def pair(p): return frozenset((p, p[::-1]))
def predict(train, ch):
    c = INV[ch]; best = None
    for code, tch in train:
        if tch == ch or tch not in INV: continue
        dd = abs(INV[tch] - c); key = (dd, INV[tch])
        if best is None or key < best[0]: best = (key, code[:2])
    return best[1]
def scores(train, test, partner=None):
    sp = sg = 0
    for code, ch in test:
        pr = predict(train, ch); a = code[:2]
        sg += pr == a
        if partner is None: sp += pr in pair(a)
        else: sp += pr in (a, partner[a])
    n = len(test); return sp / n, sg / n
out = {}
for name, E in (('primary_K3', E1), ('secondary_Yao_item8', E2)):
    real_pair, real_page = scores(K1, E)
    rnd = random.Random(20261220)
    chars = [ch for _, ch in K1]; nulls = []
    for i in range(1000):
        rnd.shuffle(chars); tr = [(c, ch) for (c, _), ch in zip(K1, chars)]
        nulls.append(scores(tr, E)[0])
    # mirror-specific control: random perfect matchings of the 100 pages
    pages = ['%02d' % i for i in range(100)]; mm = []
    for i in range(1000):
        p = pages[:]; rnd.shuffle(p); partner = {}
        for j in range(0, 100, 2): partner[p[j]] = p[j + 1]; partner[p[j + 1]] = p[j]
        mm.append(scores(K1, E, partner)[0])
    nm = sum(nulls) / len(nulls)
    out[name] = dict(n=len(E), pair_score=round(real_pair, 4), page_score=round(real_page, 4),
                     shuffled_key_mean=round(nm, 4), shuffled_key_max=round(max(nulls), 4),
                     pass_shuffled=real_pair >= max(nulls) and real_pair >= 3 * nm,
                     random_matching_mean=round(sum(mm) / len(mm), 4), random_matching_max=round(max(mm), 4),
                     pass_mirror=real_pair > max(mm))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(H, 'abba_result.json'), 'w'), indent=1)
