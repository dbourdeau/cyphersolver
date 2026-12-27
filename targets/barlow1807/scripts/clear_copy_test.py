"""Outside test (26 Dec 2026): the reading and the key of 26 Dec 2026 against the clear copy (clear_copy_nrs_gd51-3-132.txt), which was found
after the key was written. 1. words: each cipher word of reading_2026-12-26/ against the word of the copy at the same place.
2. signs: the letters the key gives, aligned with the copy's own words (the clerk leaves letters out, so letters of the copy may be skipped);
each sign counts as right or wrong. 3. control: the same with the letters of the key shuffled among the signs.
usage (from targets/barlow1807): python scripts/clear_copy_test.py"""
import collections, difflib, importlib.util, random, re
sp = importlib.util.spec_from_file_location('c', 'scripts/check_2026-12-26.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
n = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
raw = '\n'.join(l for l in open('clear_copy_nrs_gd51-3-132.txt', encoding='utf8') if l[0] != '#')
raw = raw.replace('foun`ded', 'founded').replace('u tmost', 'utmost').replace('fabrick', 'fabric').replace('Revd. Mr.', 'Revd.')
raw = raw[raw.index('Having observed'):raw.index('I have the honour to be')]
copy = [n(w) for w in re.findall(r'[A-Za-z]+', raw)]
seq = []   # (reading word, numbers or None, page)
for p in m.PAGES:
    rd = iter(open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split())
    for k, v in m.load(p):
        if k == 'P': seq.append((n(v), None, p)); continue
        r = next(rd)
        if r == '-': continue
        w = re.sub(r'\{[^>]*>([a-z]*)\}', r'\1', r).replace('[', '').replace(']', '') if not re.fullmatch(r'\[\d{4}\]', r) else r[1:-1]
        seq.append((n(w), v, p))
i0 = next(i for i, s in enumerate(seq) if s[0] == 'hauing'); seq = seq[i0:]
end = next(i for i in range(len(seq) - 1, 0, -1) if seq[i][0].startswith('discharg')); seq = seq[:end + 1]
# character-level alignment, so that words split at line ends or by a stray stop do not count as differences
A = ''.join(s[0] for s in seq); B = ''.join(copy)
own = [i for i, s in enumerate(seq) for _ in s[0]]; mapB = {}
for a, b, L in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for t in range(L): mapB[a + t] = b + t
wb = [i for i, w in enumerate(copy) for _ in w]; st = {}
for i, o in enumerate(own): st.setdefault(o, []).append(i)
same = diff = 0; D = []; pairs = []; C = []
prev = 0
for i, (w, v, p) in enumerate(seq):
    pos = st[i]; hit = [mapB[x] for x in pos if x in mapB]
    if v is None: continue
    if len(v) == 1 and m.is_code(v[0]):
        lo = max((mapB[x] for x in range(pos[0]) if x in mapB), default=-1) + 1; hi = min((mapB[x] for x in range(pos[-1] + 1, len(A)) if x in mapB), default=len(B)); C.append((p, v[0], B[lo:hi])); continue
    if len(hit) == len(pos) and hit[-1] - hit[0] == len(pos) - 1: same += 1; pairs.append((v, w, p)); continue
    diff += 1
    lo = max((mapB[x] for x in range(pos[0]) if x in mapB), default=-1) + 1; hi = min((mapB[x] for x in range(pos[-1] + 1, len(A)) if x in mapB), default=len(B))
    D.append((p, m.decode(v), w, B[lo:hi])); pairs.append((v, B[lo:hi], p))
print(f'1. cipher words {same + diff}: the same as in the clear copy {same} = {100 * same / (same + diff):.1f}%; different {diff}:')
for d in D: print('   p%s decode %-16s reading %-18s copy %s' % d)
print('2. code groups against the copy:', '; '.join(f'p{p} {c} = {b or "(nothing)"}' for p, c, b in C))
def score(dec, w):
    """fewest wrong signs when the decoded letters are laid on the copy's word in order"""
    INF = 99; row = [(0, ())] * (len(w) + 1)
    for i, (t, ch) in enumerate(dec):
        new = [(INF, ())] * (len(w) + 1); new[0] = (row[0][0] + 1, row[0][1] + ((t, 0),))
        for j in range(1, len(w) + 1):
            ok = n(ch) == w[j - 1]
            new[j] = min((row[j - 1][0] + (not ok), row[j - 1][1] + ((t, int(ok)),)), (row[j][0] + 1, row[j][1] + ((t, 0),)), new[j - 1], key=lambda x: x[0])
        row = new
    return min(row, key=lambda x: x[0])
def run(key):
    T = collections.defaultdict(lambda: [0, 0])
    for v, w, p in pairs:
        dec = [(m.core(t), key.get(m.core(t), '?')) for t in v if m.core(t)]
        if not w or not dec: continue
        for t, ok in score(dec, w)[1]: T[t][0 if ok else 1] += 1
    return T
T = run(m.KEY); g = sum(a for a, b in T.values()); b = sum(b for a, b in T.values())
print(f'3. signs laid on the words of the copy: {g + b}, right {g} = {100 * g / (g + b):.2f}%, wrong {b}')
print('   signs with a failure:', '  '.join(f'{t}={m.KEY.get(t, "?")} {a}/{a + c}' for t, (a, c) in sorted(T.items(), key=lambda x: -x[1][1]) if c))
print('   signs never wrong:', ' '.join(f'{t}={m.KEY[t]}({a})' for t, (a, c) in sorted(T.items(), key=lambda x: int(x[0])) if not c))
random.seed(1); S = []
for _ in range(20):
    ks = list(m.KEY); vs = list(m.KEY.values()); random.shuffle(vs); X = run(dict(zip(ks, vs))); S.append(sum(a for a, b in X.values()) / sum(a + b for a, b in X.values()))
print(f'4. control, 20 shuffled keys: right {100 * min(S):.1f}% to {100 * max(S):.1f}%')
