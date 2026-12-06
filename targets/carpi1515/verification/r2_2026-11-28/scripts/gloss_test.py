"""Round-2 frozen test (written 28 Nov 2026 before any key is built from round-2 data and before any held-out decode).
Decode: every group of the held-out letter -> tokens (tokens_pair, after decode_test.COLLAPSE) -> key values; a token
with no value -> '?'. For each cipher line that has a gloss in HELDOUT_GLOSS_LINES.tsv, the decoded strings of all
the line's groups are joined in order (D). The gloss line (G) is normalized as decode_test.norm (lower case, j->i,
v->u, y->i, k->c, ae/oe->e, letters only; '?' and anything in [] dropped).
Score = character similarity pooled over lines: 2 * sum LCS(D, G) / sum (len D + len G), LCS = longest common
subsequence (exact dynamic programming); '?' in D never matches.
Control: the same score for 1,000 keys made by shuffling the key's values among its signs (random.Random(20261128)).
PASS RULE (fixed in advance): real score strictly above the 99th percentile of the 1,000 shuffled scores
(the 990th smallest). Reported without a pass role: per-line scores, shuffled median and maximum, and the share of
A-glossed groups whose decode equals the normalized gloss word exactly.
usage: gloss_test.py key.tsv heldout.tsv gloss_lines.tsv letter outdir"""
import csv, sys, os, re, random
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tokens_pair import toks
from decode_test import COLLAPSE, norm, load_key
def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y and x != '?' else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]
def gnorm(g): return norm(re.sub(r'\[[^\]]*\]', '', g).replace('?', ''))
kp, hp, gp, letter, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
key = load_key(kp)
rows = [r for r in csv.DictReader(open(hp, encoding='utf8'), delimiter='\t') if r['letter'] == letter]
lines = {}
for r in rows:
    t = toks(' '.join(COLLAPSE.get(x, x) for x in r['signs'].split()))
    lines.setdefault((r['image'], r['line']), []).append((r, t))
GL = [(g['image'], g['line'], gnorm(g['gloss'])) for g in csv.DictReader(open(gp, encoding='utf8'), delimiter='\t')]
GL = [(i, l, g) for i, l, g in GL if g and (i, l) in lines]
def dec(K, ts): return ''.join(K.get(x, '?') for x in ts)
def score(K, detail=False):
    m = tot = 0; per = []
    for i, l, g in GL:
        d = ''.join(dec(K, t) for r, t in lines[(i, l)])
        c = lcs(d, g); m += c; tot += len(d) + len(g); per.append((i, l, d, g, c))
    return (2 * m / tot if tot else 0.0), per
real, per = score(key, True)
rnd = random.Random(20261128); signs = sorted(key); vals = [key[s] for s in signs]; sh = []
for _ in range(1000):
    v = vals[:]; rnd.shuffle(v); sh.append(score(dict(zip(signs, v)))[0])
sh.sort(); p99 = sh[989]
ex = n = 0
for (i, l), G in lines.items():
    for r, t in G:
        g = gnorm(r.get('gloss') or '')
        if g and g != '>': n += 1; ex += dec(key, t) == g
with open(os.path.join(out, 'per_line.tsv'), 'w', encoding='utf8') as f:
    f.write('image\tline\tdecoded\tgloss\tlcs\n')
    for x in per: f.write('\t'.join(map(str, x)) + '\n')
res = {'lines_scored': len(GL), 'real_score': round(real, 4), 'shuffled_p99': round(p99, 4), 'shuffled_median': round(sh[500], 4),
       'shuffled_max': round(sh[-1], 4), 'pass': real > p99, 'groups_with_A_gloss': n, 'groups_exact': ex, 'keyed_signs': len(key)}
open(os.path.join(out, 'RESULT.txt'), 'w').write('\n'.join('%s\t%s' % kv for kv in res.items()) + '\n')
print(res)
