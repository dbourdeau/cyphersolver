"""Tests T1-T5 of PROTOCOL.md. Usage: python3 measure.py CORPUS.txt [CORPUS2.txt ...] --lex WORDS.txt
The corpora are printed French letters of the late 16th century (see RESULTS.md); they are not in the repository."""
import sys, re, csv, math, random, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent; B = HERE.parent / 'brackx'
a = sys.argv[1:]; lexf = None
if '--lex' in a: i = a.index('--lex'); lexf = a[i+1]; a = a[:i]
random.seed(1558)
ACC = str.maketrans('àâäáãéèêëïîíôöóûùüúçñ', 'aaaaaeeeeiiiooouuuucn')
def norm(s):
    s = s.lower().translate(ACC).replace('œ', 'oe').replace('æ', 'ae').replace('v', 'u').replace('j', 'i')
    return s
text = ''.join(norm(open(f, encoding='utf-8', errors='ignore').read()) + '\n' for f in a)
words = re.findall(r'[a-z]+', text); T = ''.join(words)
N = 5; cnt = [collections.Counter() for _ in range(N+1)]
for n in range(1, N+1):
    for i in range(len(T)-n+1): cnt[n][T[i:i+n]] += 1
cnt[0][''] = len(T); memo = {}
def p(ctx, c):
    k = (ctx, c)
    if k not in memo:
        lower = p(ctx[1:], c) if ctx else 1/26
        memo[k] = (cnt[len(ctx)+1][ctx+c] + 5*lower) / (cnt[len(ctx)][ctx] + 5)
    return memo[k]
def score(segs):
    s = n = 0
    for g in segs:
        for i, c in enumerate(g): s += math.log(p(g[max(0, i-N+1):i], c)); n += 1
    return s/n, s, n
key = {r['label']: (r['value'], r['status']) for r in csv.DictReader(open(B/'key_r5.tsv', encoding='utf-8'), delimiter='\t')}
toks = []
for l in open(B/'transcription_f60r_f60v.txt', encoding='utf-8'):
    m = re.match(r'^([ABC])(\d): (.*)$', l.strip())
    if m:
        if toks and m[1] != toks[-1][0]: toks.append((m[1], None))
        toks += [(m[1], t) for t in m[3].split()]
CLEAR = {'[Comme]': 'comme', '[tant]': 'tant'}
def segs(k, relabel):
    out = ['']; seen_o = False
    for _, t in toks:
        if t is None: out.append(''); continue
        if t in CLEAR: out[-1] += CLEAR[t]; continue
        if relabel and seen_o and t == '8': t = 'ag'
        seen_o = t == 'O?'
        if t == 'O?' and relabel: continue      # flourish of Comme
        v = k.get(t, '?')
        if v == '0': continue
        if v == '?' or v.startswith('['): out.append('')
        else: out[-1] += norm(v)
    return [s for s in out if s]
r5 = {k: v[0] for k, v in key.items()}
CH = {'7': 'c', 'y': 'de', 'Ob': 'c', 'ag': 'm', '+': 'a', 'qx': 'b', 'lp': 'est', '4o': 'g', 'tri': 'dit', 'FF': '[ambassadeur]'}
r6 = dict(r5, **CH)
if __name__ == '__main__':
    print('corpus letters', len(T))
    print('r5', segs(r5, 0)); print('r6', segs(r6, 1))
    s5, s6 = score(segs(r5, 0)), score(segs(r6, 1))
    print('T1 r5 %.4f (n=%d)  r6 %.4f (n=%d)' % (s5[0], s5[2], s6[0], s6[2]))
    pop = {n: (list(cnt[n].keys()), list(cnt[n].values())) for n in (1, 2, 3)}
    alt = []
    for _ in range(5000):
        k = dict(r6)
        for l, v in CH.items():
            if v[0] != '[': k[l] = random.choices(*pop[len(v)])[0]
        alt.append(score(segs(k, 1))[0])
    alt.sort(); print('T2 random mean %.4f best %.4f; at or above r6: %d of 5000' % (sum(alt)/5000, alt[-1], sum(x >= s6[0] for x in alt)))
    L1 = [c for c, _ in cnt[1].most_common() if c not in 'kw']
    top = {n: [c for c, _ in cnt[n].most_common(300)] for n in (2, 3)}
    for l, v in CH.items():
        if v[0] == '[': continue
        cand = sorted(set(L1 if len(v) == 1 else top[len(v)]) | {v}, key=lambda c: -score(segs(dict(r6, **{l: c}), 1))[0])
        print('T3', l, '=', v, 'rank', cand.index(v)+1, 'of', len(cand), 'first', cand[:4])
    c = collections.Counter(t for _, t in toks); res = collections.defaultdict(list)
    for l, (v, st) in key.items():
        if st == 'firm' and len(v) == 1 and v != '0' and l not in CH:
            cand = sorted(L1, key=lambda x: -score(segs(dict(r6, **{l: x}), 1))[0])
            res[min(c[l], 4)].append(cand.index(norm(v))+1)
    for n in sorted(res): print('T4 tokens', n if n < 4 else '4+', 'labels', len(res[n]), 'rank1', sum(r == 1 for r in res[n]), 'rank<=3', sum(r <= 3 for r in res[n]))
    lex = set(words) | (set(re.findall(r'[a-z]+', norm(open(lexf, encoding='utf-8').read()))) if lexf else set())
    lex = {w for w in lex if len(w) == 11}; print('T5 lexicon, 11 letters:', len(lex))
    PT = '7 dag3 + Zo dag A t qx 5 q f'.split(); known = {t: r5[t] for t in PT if t not in ('7', '+', 'qx')}
    pat = lambda k: re.compile('^' + ''.join(k.get(t) or '.' for t in PT) + '$')
    print('T5 real', pat(known).pattern, sorted(w for w in lex if pat(known).match(w)))
    vals = [v for l, (v, st) in key.items() if st == 'firm' and len(v) == 1 and v != '0']; hit = 0; ex = []
    for _ in range(2000):
        q = pat(dict(zip(known, random.sample(vals, len(known))))); m = [w for w in lex if q.match(w)]
        if m: hit += 1; ex.append((q.pattern, m[0]))
    print('T5 controls with a match: %d of 2000' % hit, ex[:3])
