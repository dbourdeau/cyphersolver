"""Test 4 support (written after the stamp of plan/MANIFEST.sha256; not part of the frozen tests): compare the blind
helper's image readings (helper/sheng_rows.tsv, helper/t331_groups.tsv) with our settled transcriptions of 7150 and
7153 and with the upstream transcription of 7153. Writes results/t4_helper_7150.tsv and results/t4_helper_7153.tsv."""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import IN, settled_body, upstream_body, load_h1, load_upstream_key

HERE = os.path.dirname(os.path.abspath(__file__)); HEL = os.path.join(HERE, '..', 'helper'); OUT = os.path.join(HERE, '..', 'results')
H1 = load_h1(); UP = load_upstream_key()

# 7150: the helper counts rows on p044 one lower than our readers (address line not counted); elsewhere the same.
PAGE = {'v7p04_p044': ('04', '44', 1), 'v7p04_p045': ('04', '45', 0), 'v7p04_p046': ('04', '46', 0),
        'v7p05_p001': ('05', '1', 0), 'v7p05_p002': ('05', '2', 0)}
ours = {}
for r in csv.DictReader(open(os.path.join(IN, 'settled_7150.tsv'), encoding='utf8'), delimiter='\t'):
    ours[(r['part'], r['page'], r['B_row'], r['B_col'])] = r
n = agree = 0
with open(os.path.join(OUT, 't4_helper_7150.tsv'), 'w', encoding='utf8') as f:
    f.write('part\tpage\trow\tcol\tB\tD\tsettled_status\tsettled\thelper\thelper_alt\tagree\n')
    for h in csv.DictReader(open(os.path.join(HEL, 'sheng_rows.tsv'), encoding='utf8'), delimiter='\t'):
        part, page, off = PAGE[h['page']]
        k = (part, page, str(int(h['row']) + off), h['col'])
        o = ours.get(k)
        if not o: continue
        s = o['settled'] or ''
        a = 'yes' if s and s == h['reading'] else ('unsettled' if not s else 'no')
        n += 1; agree += a == 'yes'
        f.write('\t'.join([*k, o['B'], o['D'], o['status'], s, h['reading'], h['alternative'], a]) + '\n')
print(f'7150: {n} cells compared, {agree} identical to the settled reading')

# 7153: helper body = rows 1..12 of form 1 after the marker, plus form 2; struck rows left out
hb = []
for line in open(os.path.join(HEL, 't331_groups.tsv'), encoding='utf8'):
    if line.startswith('#'): continue
    f = line.rstrip('\n').split('\t')
    if len(f) < 4 or not f[1].isdigit() or not re.fullmatch(r'[0-9?]{4}', f[3]): continue
    if len(f) > 5 and f[5] == 'yes': continue
    hb.append((f[0], f[1], f[2], f[3], f[4] if len(f) > 4 else ''))
i = next(k for k, x in enumerate(hb) if x[3] == '3163')
hb = hb[i + 1:]
ob = [v or '?' for v, r in settled_body('7153')]
ub = upstream_body()
print(f'7153 bodies: helper {len(hb)}, ours {len(ob)}, upstream {len(ub)}')
def nw(A, B):
    """Global alignment of two code lists (match 2, one digit off -1, else -2, gap -2)."""
    n, m = len(A), len(B); S = [[0] * (m + 1) for _ in range(n + 1)]; T = [[''] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): S[i][0] = -2 * i; T[i][0] = 'u'
    for j in range(1, m + 1): S[0][j] = -2 * j; T[0][j] = 'l'
    sc = lambda a, b: 2 if a == b else (-1 if sum(x != y for x, y in zip(a, b)) <= 1 else -2)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i][j], T[i][j] = max((S[i-1][j-1] + sc(A[i-1], B[j-1]), 'd'), (S[i-1][j] - 2, 'u'), (S[i][j-1] - 2, 'l'))
    i, j, al = n, m, []
    while i or j:
        t = T[i][j]
        if t == 'd': al.append((i - 1, j - 1)); i -= 1; j -= 1
        elif t == 'u': al.append((i - 1, None)); i -= 1
        else: al.append((None, j - 1)); j -= 1
    return al[::-1]


# upstream and ours are both 118 groups in the same order (results/t1_reproduce.json); the helper is aligned to upstream
pairs = nw(ub, [x[3] for x in hb])
with open(os.path.join(OUT, 't4_helper_7153.tsv'), 'w', encoding='utf8') as f:
    f.write('n\tupstream\tupstream_value\tgrade\tours_settled\thelper\thelper_alt\tH1(upstream code)\tH1(ours)\tnote\n')
    for a, b in pairs:
        u = ub[a] if a is not None else '-'; o = ob[a] if a is not None else '-'
        h = hb[b] if b is not None else ('', '', '', '-', '')
        note = '' if u == o == h[3] else 'differs'
        f.write('\t'.join([str(a + 1) if a is not None else '-', u, UP.get(u, ('', ''))[0], UP.get(u, ('', ''))[1], o,
                           h[3], h[4][:40], H1.get(u, ''), H1.get(o, ''), note]) + '\n')
