"""Controls A and B. Usage: check.py values.tsv (of PR #4279). Reads the tables and the telegrams from git at the commit before the change."""
import sys, re, random, math, unicodedata, collections, subprocess, pathlib
R = str(pathlib.Path(__file__).resolve().parent)
def git(p): return subprocess.run(['git', '-C', R, 'show', '0c0172221ae640dd20f742c26187ef4be15492ed:targets/nunez1899/' + p], capture_output=True, text=True, check=True).stdout
def n(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).strip()
def table(txt, ci=0, vi=1):
    t = collections.defaultdict(list)
    for l in txt.splitlines():
        if l.startswith('#') or not l.strip(): continue
        p = l.split('\t')
        if p[0] == 'code' or len(p) < 2 or p[1].strip() in ('', '?'): continue
        t[n(p[0])].append(p[1].strip())
    return t
W = table(git('camacho1902_09/values.tsv')); L = table(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
words = [l.split('\t') for l in git('copiadores1893/words.tsv').splitlines() if l and not l.startswith('#') and not l.startswith('catalogue')]
print('FILLS')
fill = {}
for p in words:
    if p[4] == 'O':
        k = n(p[2]); print(p[0], p[1], p[2], '| W', W.get(k), '| L', L.get(k))
        v = W.get(k) or L.get(k)
        if v: fill[k] = v
print('NEAR (first 5 letters)')
for k in sorted({n(p[2]) for p in words if p[4] == 'O'} - set(fill)):
    print(k, {c: v for t in (W, L) for c, v in t.items() if c[:5] == k[:5]})
# control A
norm = lambda s: {n(x).strip(' .') for x in re.split(r' / ', s)}
pairs = [(n(p[2]), n(re.sub(r'\(.*', '', p[3])).strip(' .')) for p in {(q[2]): q for q in words if q[4] in 'TN'}.values()]
pairs = [(c, v) for c, v in pairs if c in L]
def agree(t): return sum(any(v in norm(x) for x in t[c]) for c, v in pairs)
print('A: in list', len(pairs), 'agree', agree(L), 'not:', [(c, v, L[c]) for c, v in pairs if not any(v in norm(x) for x in L[c])])
rng = random.Random(1893); codes = list(L); vals = [L[c] for c in codes]; best = collections.Counter()
for _ in range(10000):
    best[sum(any(v in norm(x) for x in rng.choice(vals)) for c, v in pairs)] += 1  # each needed code gets a value set at random
print('A shuffled', sorted(best.items()))
# control B
corp = []
for f in ('may_june1899/telegrams.md', 'camacho1902_09/telegrams.md', 'ministro1894_99/reading.md', 'ministro1894_99/readings.md', 'reading_9926.md', 'zamacona1910/readings.md', 'ministro1894_99/decryption.txt'):
    for l in git(f).splitlines():
        if l.startswith('>') or 'Translation of the time' in l or f.endswith('.txt'): corp.append(l.lstrip('> '))
txt = lambda s: re.sub(r' +', ' ', re.sub(r'[^a-zñ0-9% ]', ' ', n(s.replace('ñ', '\x01')).replace('\x01', 'ñ')))
C = ' '.join(txt(l) for l in corp); print('corpus chars', len(C)); print(C[:300])
N = 5; cnt = [collections.defaultdict(collections.Counter) for _ in range(N)]
for i in range(len(C)):
    for k in range(N):
        if i >= k: cnt[k][C[i - k:i]][C[i]] += 1
V = 39
def pr(h, c):
    p = 1 / V
    for k in range(N):
        x = cnt[k].get(h[len(h) - k:] if k else '')
        if not x: break
        s = sum(x.values()); t = len(x); p = (x[c] + t * p) / (s + t)
    return p
def lp(s):
    s = ' ' * 4 + txt(s).strip() + ' '
    return sum(math.log(pr(s[i - 4:i], s[i])) for i in range(4, len(s))), len(s) - 4
T = {  # {code} = word still open on main, filled by W or L; [x] left out
 '10820': 'estando aun | negociaciones | hable ud con {crossing} y | en juicio de ud para publicar ni mensaje del | o el del | o guardar | segun convenga',
 '10823': 'si {crossing} esta ausente hablele por conducto su secretario pues pendiendo asunto de berlin conviene oir su opinion antes de hacer {ropilla} digame si conoce {verdugos} informe | s bleichroeder {cadet} aluden periodicos',
 '10824': 'suspenda {ropilla} mientras pongo en claro {embreadura} situacion puede ud obrar con nuevos certificados de | como con anteriores',
 '10825': '| son diversos a ciento diez {relajo} | 5%'}
def score(f):
    out = {}; a = b = 0
    for t, s in T.items():
        x = y = 0
        for seg in s.split('|'):
            seg = re.sub(r'\{(\w+)\}', lambda m: f[m[1]], seg)
            if not seg.strip(): continue
            u, v = lp(seg); x += u; y += v
        out[t] = x / y; a += x; b += y
    out['all'] = a / b; return out
true = {k: v[0].split(' / ')[0] for k, v in fill.items()}; print('used', true)
obs = score(true); hit = collections.Counter(); M = 10000; allv = [x.split(' / ')[0] for v in vals for x in v]
sl = {k: 0 for k in true}
for _ in range(M):
    d = score({k: rng.choice(allv) for k in true})
    for t in obs: hit[t] += d[t] >= obs[t]
print('B', {t: (round(obs[t], 3), f'{hit[t]}/{M}') for t in obs})
for k in true:
    print('  one word', k, sum(score({**true, k: v})['all'] >= obs['all'] for v in allv), 'of', len(allv))
print('? in camacho1902_09:')
for l in git('camacho1902_09/values.tsv').splitlines():
    if '\t?\t' in l: print(l, '| L', L.get(n(l.split('\t')[0])))
