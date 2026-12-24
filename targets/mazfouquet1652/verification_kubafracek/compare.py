"""Compare the blind transcription with the target's files, and test key.tsv on ff. 27v-28r.
Run from any folder: python compare.py    (standard library only, no random state outside the fixed seed)"""
import difflib, math, os, random, re
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H)
def rd(*p):
    with open(os.path.join(*p), encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
NAME = {'rs': 'M', 'tb': 't', 'E=': 'T'}          # names of three signs in the target's list
# sign with a blob and curl at the foot (key.tsv: g); the blind file wrote 9 for both shapes. Settled on the image.
G = {('23r01', 1), ('26r01', 20), ('27v02', 0), ('27v06', 0), ('28r02', 0), ('28r05', 1), ('28r16', 13)}
def toks(s): return [t for t in s.split() if t != '/' and not t.startswith('{')]
blind = {}
for i, s in rd(H, 'blind_transcription.txt'):
    out = []
    for n, t in enumerate(toks(s)):
        doubt = t.endswith('?'); t = t.rstrip('?')
        if (i, n) in G:
            assert t == '9', (i, n, t); t = 'g'
        out.append((NAME.get(t, t), doubt))
    blind[i] = out

def align(label, mine, theirs):
    a = [t for _, t in mine]; b = [t for _, t in theirs]
    same = 0; diffs = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if op == 'equal': same += j - i
        else: diffs.append((op, ' '.join('%s:%s' % x for x in mine[i:j]), ' '.join('%s:%s' % x for x in theirs[k:l])))
    base = lambda t: re.sub(r'(?<=\d)[gamc]$', '', t)
    near = sum(1 for o, x, y in diffs if o == 'replace' and [base(p.split(':')[1]) for p in x.split()] == [base(p.split(':')[1]) for p in y.split()] for _ in x.split())
    print('%s: blind %d signs, file %d signs, same %d (%.1f%% of file); same figures but another accent %d' % (label, len(a), len(b), same, 100 * same / len(b), near))
    for d in diffs: print('   %-8s blind [%s]  file [%s]' % d)

print('A. Bare runs of f. 23v and f. 23r')
order = ['23r07', '23v02', '23v03', '23v04', '23v05', '23v06', '23v07', '23v09', '23v10', '23v11', '23v16', '23v17']
theirs = []
for r in rd(T, 'f23_bare_runs.tsv'):
    if r[0].startswith('27r'): continue
    s = re.sub(r'\[58 struck\]', '', r[1]).replace('12[.]', '12')
    theirs += [(r[0], x) for x in s.split()]
f23 = [(i, t) for i in order for t, _ in blind[i]]
# 23v05 also holds signs with an old gloss: keep only 5 f m
f23 = [x for n, x in enumerate(f23) if x[0] != '23v05' or n - f23.index(('23v05', '23g')) in (5, 6, 7)]
theirs = [(i, {'M': '36m', 'rs': 'M'}.get(t, t)) for i, t in theirs]
align('f. 23', f23, theirs)

print('B. Glossed runs of ff. 26r-27r (measure/holdout_f26-27.tsv)')
mine = [(i, t) for i in blind if i[:3] in ('26r', '26v', '27r') for t, _ in blind[i]]
theirs = [(r[0], x) for r in rd(T, 'measure', 'holdout_f26-27.tsv') for x in r[1].split()]
align('ff. 26-27', mine, theirs)

print('C. key.tsv, as it stood before this work, on ff. 27v-28r (not used by the earlier work)')
key = {r[0]: r[1] for r in rd(T, 'key.tsv')}
EXP = {'S.A.R.': 'sonaltesseroyale', '(null)': '', 'M.': 'm', 'M. de Bouillon': 'mdebouillon', 'M. de Turenne': 'mdeturenne'}
def norm(s):
    s = re.sub('[^a-z?]', '', s.lower()); return s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
def look(t, k):
    if t in k: return EXP.get(k[t], k[t])
    if re.fullmatch(r'\d+', t):                    # same rule as measure.py
        c = {k[t + d] for d in 'gamc' if t + d in k}
        if len(c) == 1: v = c.pop(); return EXP.get(v, v)
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
gl = [(i, g) for i, g in rd(H, 'holdout2_f27v-28r.tsv') if g != '-']
def dec(i, k): return [look(t, k) for t, _ in blind[i]]
def score(k, sel):
    A = B = ''
    d = 0
    for i, g in sel:
        a = norm(''.join('?' if v is None else v for v in dec(i, k))); b = norm(g)
        d += lev(a, b); A += a; B += b
    return 1 - d / max(len(A), len(B)), len(B)
full = [(i, g) for i, g in gl if None not in dec(i, key)]
n = sum(len(blind[i]) for i, _ in gl); c = sum(v is not None for i, _ in gl for v in dec(i, key))
print('signs with a value %d of %d; runs with all signs in the key %d of %d' % (c, n, len(full), len(gl)))
for lab, sel in (('fully covered runs', full), ('all scored runs, missing sign = error', gl)):
    s, m = score(key, sel); rnd = random.Random(23202); ks = list(key); w = []
    for _ in range(1000):
        v = [key[x] for x in ks]; rnd.shuffle(v); w.append(score(dict(zip(ks, v)), sel)[0])
    print('  %s: %.3f on %d letters; 1000 permuted keys: best %.3f, mean %.3f' % (lab, s, m, max(w), sum(w) / 1000))
for i, g in gl + [('28r17', '(no old gloss)')]:
    print('  ', i, '|'.join('<%s>' % t if v is None else v for (t, _), v in zip(blind[i], dec(i, key))), ' = ', g)

print('D. Address leaf: 10 14 14 18 40 61 71 67 19 70 = a b b e f o u qu e t ?')
num = [int(t) for t, _ in blind['24addr']]
print('groups after the struck one:', num[1:])
def fits(nums, units):
    """one value per number, homophones allowed, and the numbers run in alphabetical order"""
    m = {}
    for x, u in zip(nums, units):
        if m.setdefault(x, u) != u: return False
    v = [m[x] for x in sorted(m)]
    return v == sorted(v)
core = num[1:11]
U = ['a', 'b', 'b', 'e', 'f', 'o', 'u', 'qu', 'e', 't']
print('fits:', fits(core, U), ' '.join('%d=%s' % x for x in sorted(set(zip(core, U)))))
rnd = random.Random(1652); N = 1000000; hit = 0; x = core[:]
for _ in range(N):
    rnd.shuffle(x); hit += fits(x, U)
print('the ten numbers in random order: %d of %d fit; exact %d of %d' % (hit, N, 2, math.factorial(10) // 2))
# control: any other ten-letter stretch of the period French text of the letter, at any of the three places in the row
txt = open(os.path.join(T, 'f23_reading.txt'), encoding='utf-8').read().split('f. 23r\n')[1].split('Address leaf')[0].lower()
for a, b in (('é', 'e'), ('ç', 'c'), ('ù', 'u'), ('à', 'a'), ('j', 'i'), ('v', 'u')): txt = txt.replace(a, b)
units = re.findall('qu|[a-z]', re.sub('[^a-z]', '', txt)); win = tot = 0
for k in range(len(num) - 1 - 10 + 1):
    seg = num[1 + k:11 + k]
    for j in range(len(units) - 9):
        tot += 1; win += fits(seg, units[j:j + 10])
print('ten-unit stretches of the letter text tried on every ten-number stretch: %d of %d fit' % (win, tot))
