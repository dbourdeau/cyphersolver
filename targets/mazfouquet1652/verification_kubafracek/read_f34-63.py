"""Apply key.tsv, then new_values.tsv, then context_values.tsv to the blind transcription of ff. 34v-35r, 50r-52r, 63r-v; count words; controls.
Run from any folder: python read_f34-63.py    (standard library only, fixed seed)"""
import math, os, random, re, unicodedata
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H)
def rd(*p):
    with open(os.path.join(*p), encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
NAME = {'rs': 'M', 'tb': 't', 'E=': 'T'}
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub('[^a-z0-9]', '', s).replace('j', 'i').replace('y', 'i').replace('v', 'u')
FULL = {'S.A.R.': 'SAR', '(null)': '', 'M.': 'm'}
clean = lambda v: FULL.get(v, re.sub(r'\(.*\)|,.*', '', v))
key = {r[0]: clean(r[1]) for r in rd(T, 'key.tsv')}
new = {r[0]: clean(r[1]) for r in rd(H, 'new_values.tsv') if r[0] not in key and '?' not in r[1]}
ctx = {r[0]: (clean(r[1]).strip(), r[2]) for r in rd(H, 'context_values.tsv')}
# places where a value of the lists cannot stand; the sign is left unread there
UNREAD = {('*', '89g'), ('*', '34'), ('*', '40'), ('*', '74g'), ('50r.03', 's'), ('52r.09', '74'), ('63v.03', '27'), ('63r.08', '54'), ('51v.15', '29g'), ('51v.15', '40g'),
          ('50r.01', '80a'), ('63r.04', '73'), ('*', '30')}
# upright ticks that both a grave and an acute value would fit: settled by the words, so never counted as sure
TICK = {('34v.01', '83v'): '83g', ('34v.07', '83v'): '83g', ('52r.04', '83v'): '83g', ('51v.18', '84v'): '84a', ('63r.06', '85v'): '85g'}
runs = []
for r in rd(H, 'blind_transcription_f34-63.txt'):
    s = ['??' if t.endswith('??') else t.rstrip('?') for t in r[1].split() if t != '/' and not t.startswith('{')]
    runs.append((r[0], [NAME.get(t, t) for t in s]))
def one(t, k):
    """value of a sign: as written; for an upright tick (v) or no tick at all, the single accented value if there is only one"""
    if t in k: return k[t], 0
    m = re.fullmatch(r'(\d+)(v?)', t)
    if m:
        c = {k[m[1] + d] for d in ('ga' if m[2] else 'gamc') if m[1] + d in k}
        if len(c) == 1: return c.pop(), 0 if m[2] else 1
def value(i, n, S):
    """(letters, class): 0 key.tsv, 1 new_values.tsv, 2 context m, 3 context s or a settled tick, 4 unread"""
    t = S[n]
    if (i, t) in UNREAD or ('*', t) in UNREAD or t == '15' and n + 1 < len(S) and S[n + 1] in ('60m', '74m', '30'): return '<%s>' % t, 4
    if t == 'P': return '', 3                                    # struck through in 52r.15
    u = TICK.get((i, t))
    if u: return (ctx[u][0] if u in ctx else key[u]), 3
    if t[-1] == 'v' and t[:-1] + 'g' in ctx and t[:-1] + 'a' not in key: t = t[:-1] + 'g'
    if t in ctx: return ctx[t][0], 2 if ctx[t][1] == 'm' else 3
    for c, k in ((0, key), (1, new)):
        x = one(t, k)
        if x: return x[0], 3 if x[1] else c
    return '<%s>' % t, 4
def letters(v): return v if v.startswith('<') else norm(v)
words = []; count = Counter(); signs = Counter(); per = {}; bad = 0; leafsign = Counter()
reading = dict(rd(H, 'reading_f34-63.tsv'))
for i, S in runs:
    val = [value(i, n, S) for n in range(len(S))]; seq = []; owner = []
    for n, (v, c) in enumerate(val): L = re.findall('<[^>]*>|.', letters(v)); seq += [(x, c) for x in L]; owner += [S[n]] * len(L)
    for _, c in val: signs[c] += 1
    leaf = 'ff. 34v-35r' if i[0] == '3' else 'ff. 50r-52r' if i[0] == '5' else 'f. 63r-v'; leafsign[leaf] += len(S)
    # a word = blank-separated item; titles written with one sign count as their words
    p = 0
    for w in reading[i].split():
        m = re.fullmatch(r'(.*)\{(=?)(.*)\}', w); shown, eq, got = (m[1], m[2], m[3]) if m else (w, '', w)
        want = [x if x.startswith('<') else norm(x) for x in re.findall('<[^>]*>|[^<]', got)]; want = [x for x in want if x]
        part = seq[p:p + len(want)]
        if [x for x, _ in part] != want:
            bad += 1; print('MISFIT', i, w, ''.join(x for x, _ in seq[p:p + 12])); break
        p += len(want); c = max([c for _, c in part] or [4])
        if shown.startswith('<') and not eq: c = 4
        elif m and not eq: c = 3
        elif eq and shown == '<nt>': c = 4
        words.append((i, w, c, tuple(dict.fromkeys(owner[p - len(want):p])))); count[c] += 1; per.setdefault(leaf, Counter())[c] += 1
    else:
        if p != len(seq): bad += 1; print('REST', i, ''.join(x for x, _ in seq[p:]))
assert not bad
N = sum(signs.values())
print('signs: %d (%s)' % (N, ', '.join('%s %d' % x for x in leafsign.items())))
p1 = sum(one(t, key) is not None for _, S in runs for t in S); p2 = sum((one(t, key) or one(t, new)) is not None for _, S in runs for t in S)
e1 = sum(t in key for _, S in runs for t in S)
print('pass 1, key.tsv unchanged: %d signs have a value (%.1f%%), %d of them exactly as written' % (p1, 100 * p1 / N, e1))
print('pass 2, new_values.tsv added: %d signs (%.1f%%)' % (p2, 100 * p2 / N))
LAB = ('A key.tsv alone', 'B with new_values.tsv', 'C with a context value seen in two or more places', 'D probable: one-place value, missing or upright tick settled by sense, or a sign that differs', 'E unread')
for name, c in list(per.items()) + [('all', count)]:
    n = sum(c.values()); print('words %s: %d;' % (name, n), '; '.join('%s %d' % (LAB[k][0], c[k]) for k in range(5)), '; A+B %.1f%%, A+B+C %.1f%%' % (100 * (c[0] + c[1]) / n, 100 * (c[0] + c[1] + c[2]) / n))
for l in LAB: print('   ', l)

# Language control. Trigram model from the clear French of the same leaves; no gloss exists to score against.
clear = ' '.join(x for r in rd(H, 'blind_transcription_f34-63.txt') for x in r[2:]); C = norm(clear)
tri, bi, uni = Counter(C[i:i + 3] for i in range(len(C) - 2)), Counter(C[i:i + 2] for i in range(len(C) - 1)), Counter(C)
def lm(s):
    t = 0
    for a in range(2, len(s)):
        x, y, z = s[a - 2], s[a - 1], s[a]
        q = (uni[z] + .5) / (len(C) + 18); q = (bi[y + z] + 5 * q) / (uni[y] + 5); q = (tri[x + y + z] + 5 * q) / (bi[x + y] + 5); t += math.log(q)
    return t
def text(k, S): return '|'.join(norm(v[0]) if (v := one(t, k)) else '|' for t in S)
def lscore(k):
    t = n = 0
    for _, S in runs:
        for s in re.split(r'\|\|+', text(k, S)):
            s = s.replace('|', '')
            if len(s) > 2: t += lm(s); n += len(s) - 2
    return t / n
print('LM trained on %d letters of clear text' % len(C)); real = lscore(key); rnd = random.Random(2320234); ks = list(key); w = []
for _ in range(1000):
    v = [key[x] for x in ks]; rnd.shuffle(v); w.append(lscore(dict(zip(ks, v))))
print('pass 1, mean log-probability per letter: key.tsv %.3f; 1000 permuted keys: best %.3f, mean %.3f' % (real, max(w), sum(w) / 1000))

# Control for each context value: every other value of the lists is put in the same places and scored the same way.
pool = sorted({norm(v) for v in key.values()} | {norm(v) for v in new.values()} | {norm(v) for v, _ in ctx.values()} - {''})
pool = [x for x in pool if x]
print('context values: rank of the chosen value among %d values put in the same places (trigram score of the four signs on each side, per letter)' % len(pool))
res = []
for t, (v, c) in ctx.items():
    if not v: continue
    where = [(i, S, n) for i, S in runs for n, x in enumerate(S) if x == t and (i, t) not in UNREAD]
    def sc(x):
        a = b = 0
        for i, S, n in where:
            L = [value(i, m, S) for m in range(max(0, n - 4), min(len(S), n + 5))]; k = min(4, n)
            l = ''.join('' if q[0][:1] == '<' else norm(q[0]) for q in L[:k]); r = ''.join('' if q[0][:1] == '<' else norm(q[0]) for q in L[k + 1:])
            a += lm(l + norm(x) + r); b += max(1, len(l + norm(x) + r) - 2)
        return a / b
    s0 = sc(v); res.append((t, v, c, len(where), 1 + sum(sc(x) > s0 for x in pool if x != norm(v))))
for r in res: print('   %-5s %-14s %s  places %d  rank %d' % r)
m = [r[4] for r in res if r[2] == 'm']; s = [r[4] for r in res if r[2] == 's']
print('class m: %d of %d in the first ten; class s: %d of %d' % (sum(x <= 10 for x in m), len(m), sum(x <= 10 for x in s), len(s)))
