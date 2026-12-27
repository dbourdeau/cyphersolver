"""monterrey1675, 26 Dec 2026: key v6 on the letter of 23 Oct 1675 (Mss/2410 f. 272r-v), which was not used to make key v5 or key v6 and
has a translation of the time. The letter was already used once, to test key v5 (M10), so this is a second look at a seen passage and
not a held-out test. Same measure as tools/holdout/measure.py, metric "char": letters matched by difflib over the longer of the two
texts; controls = the values shuffled among the codes that occur (200 times).
Usage (from the target folder): python3 -I scripts/score_1023.py"""
import difflib, random, re
def load(p): return dict((l.rstrip('\n').split('\t') + [''])[:2] for l in open(p, encoding='utf-8') if '\t' in l)
T = [t for t in open('verification/holdout_v9.txt').read().split() if t not in ('|', '?')]
REF = re.sub(r'[^a-z]', '', open('verification/reference_v9.txt').read())
VOWEL = {'+', 'sg_lambda', 'sg_lam', 'sg_T', 'T', '#wave', '#dcross'}
def score(k, G):
    s = ''.join(k.get(t, '') for t in G)
    return sum(b.size for b in difflib.SequenceMatcher(None, s, REF, autojunk=False).get_matching_blocks()) / max(len(s), len(REF))
for name in ('key_v5', 'key_v6 without 189', 'key_v6'):   # 189 was taken from this letter, so only the line without it says anything
    k = load(f'verification/{name.split()[0]}.tsv'); G = list(T)
    if 'without' in name: del k['189']
    if name != 'key_v5':
        G = [G[i - 1] if t == 'N' and i else t for i, t in enumerate(G)]
        G = [t + "'" if t + "'" in k and i + 1 < len(G) and G[i + 1] in VOWEL else t for i, t in enumerate(G)]
    real = score(k, G); codes = sorted({t for t in G if t in k}); rnd = random.Random(16751024); best = 0
    for _ in range(200):
        v = [k[c] for c in codes]; rnd.shuffle(v); best = max(best, score(dict(zip(codes, v)), G))
    print(f'{name}: {real:.4f}, best of 200 shuffled keys {best:.4f}')
