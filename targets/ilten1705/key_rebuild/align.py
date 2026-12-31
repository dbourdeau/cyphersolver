"""Automatic aligner of code groups with interlinear glosses. See PROTOCOL.md."""
import re, sys, math, random, unicodedata, collections, os
HERE = os.path.dirname(os.path.realpath(__file__))
LMAX = 16
LEN = [.03, .14, .34, .22, .09, .05, .03, .02, .02, .015, .01, .01, .008, .006, .005, .003, .003]
ALPHA, CROSS = 0.6, math.log(0.12)

def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ß', 'ss'))
    return re.sub('[^a-z]', '', s)

def blocks(path, start=None):
    """Each block: list of (group, run index), list of normalised run glosses."""
    txt = open(path, encoding='utf-8').read()
    out, cur, letter = [], None, start
    body = []
    for line in txt.splitlines():
        m = re.match(r'## ([A-D])\.', line)
        if m: body.append('\x00' + m.group(1)); continue
        if line.startswith('#'): continue
        body.append(line)
    txt = '\n'.join(body)
    pos = 0
    for m in re.finditer(r'\x00([A-D])|\[([0-9.?]+) = ([^\]]*)\]', txt):
        gap = txt[pos:m.start()]; pos = m.end()
        if m.group(1): letter = m.group(1); cur = None; continue
        if re.search(r'\w', gap): cur = None
        if m.group(3).strip() == '---': cur = None; continue
        if cur is None:
            cur = dict(letter=letter, toks=[], runs=[]); out.append(cur)
        k = len(cur['runs'])
        cur['toks'] += [(g, k) for g in m.group(2).split('.')]
        cur['runs'].append(norm(m.group(3)))
    for b in out:
        b['text'] = ''.join(b['runs'])
        b['own'] = [i for i, r in enumerate(b['runs']) for _ in r]
    return out

def lp0(n): return math.log(LEN[n]) - n * math.log(18)

def sample(b, cnt, tot, rng, T):
    toks, text, own = b['toks'], b['text'], b['own']
    n, L = len(toks), len(text)
    def w(i, a, z):
        g, r = toks[i]; s = text[a:z]
        c = cnt[g][s] if '?' not in g else 0
        t = tot[g] if '?' not in g else 0
        v = math.log((c + ALPHA * math.exp(lp0(z - a))) / (t + ALPHA))
        return v + CROSS * sum(1 for x in own[a:z] if x != r)**.5 if z > a else v
    B = [[-math.inf] * (L + 1) for _ in range(n + 1)]; B[n][L] = 0
    W = {}
    for i in range(n - 1, -1, -1):
        for a in range(L + 1):
            xs = []
            for z in range(a, min(L, a + LMAX) + 1):
                if B[i + 1][z] > -math.inf:
                    x = w(i, a, z) / T; W[i, a, z] = x; xs.append(x + B[i + 1][z])
            if xs:
                m = max(xs); B[i][a] = m + math.log(sum(math.exp(x - m) for x in xs))
    cut, a = [0], 0
    for i in range(n):
        zs = [z for z in range(a, min(L, a + LMAX) + 1) if B[i + 1][z] > -math.inf]
        ps = [W[i, a, z] + B[i + 1][z] - B[i][a] for z in zs]
        a = rng.choices(zs, [math.exp(p) for p in ps])[0]; cut.append(a)
    return cut

def joint(bl, cuts):
    cnt, tot, s = collections.defaultdict(collections.Counter), collections.Counter(), 0
    for b, c in zip(bl, cuts):
        for i, (g, r) in enumerate(b['toks']):
            v = b['text'][c[i]:c[i + 1]]
            q = ALPHA * math.exp(lp0(len(v)))
            if '?' in g: s += lp0(len(v))
            else:
                s += math.log((cnt[g][v] + q) / (tot[g] + ALPHA)); cnt[g][v] += 1; tot[g] += 1
            if v: s += CROSS * sum(1 for x in b['own'][c[i]:c[i + 1]] if x != r)**.5
    return s

def fit(bl, restarts=12, sweeps=120, seed=3112):
    best = None
    for k in range(restarts):
        rng = random.Random(seed + k)
        cnt, tot, cuts = collections.defaultdict(collections.Counter), collections.Counter(), [None] * len(bl)
        def add(j, d):
            b, c = bl[j], cuts[j]
            for i, (g, _) in enumerate(b['toks']):
                if '?' in g: continue
                cnt[g][b['text'][c[i]:c[i + 1]]] += d; tot[g] += d
        for t in range(sweeps):
            T = max(.15, 1.6 * (1 - t / (sweeps * .85)))
            order = list(range(len(bl))); rng.shuffle(order)
            for j in order:
                if cuts[j]: add(j, -1)
                cuts[j] = sample(bl[j], cnt, tot, rng, T); add(j, 1)
        s = joint(bl, cuts)
        if best is None or s > best[0]: best = (s, [list(c) for c in cuts])
    return best

def key_of(bl, cuts):
    d = collections.defaultdict(collections.Counter)
    for b, c in zip(bl, cuts):
        for i, (g, _) in enumerate(b['toks']):
            if '?' not in g: d[g][b['text'][c[i]:c[i + 1]]] += 1
    return {g: (c.most_common(1)[0][0], c.most_common(1)[0][1], sum(c.values())) for g, c in d.items()}

def placed(b, val):
    """Largest set of tokens with a value in val placed exactly, the others free. Returns the token indexes."""
    toks, text = b['toks'], b['text']; L = len(text)
    cur = {0: (0, ())}
    for i, (g, _) in enumerate(toks):
        nxt = {}
        def put(z, x):
            if z not in nxt or x[0] > nxt[z][0]: nxt[z] = x
        for a, (n, s) in cur.items():
            for z in range(a, min(L, a + LMAX) + 1): put(z, (n, s))
            v = val.get(g)
            if v and text.startswith(v, a): put(a + len(v), (n + 1, s + (i,)))
        cur = nxt
    return cur[L][1] if L in cur else ()

def evaluate(pairs, skip=()):
    """pairs: (block, {group: value}); gives hits, tested, hit groups, tested groups"""
    h = t = 0; hg, tg, miss = collections.Counter(), collections.Counter(), []
    for b, val in pairs:
        val = {g: v for g, v in val.items() if v and g not in skip}
        p = placed(b, val)
        for i, (g, _) in enumerate(b['toks']):
            if g in val:
                t += 1; tg[g] += 1
                if i in p: h += 1; hg[g] += 1
                else: miss.append((g, val[g], b['text']))
    return h, t, len(hg), len(tg), miss

def control(pairs, skip, n=200, seed=77):
    rng, res = random.Random(seed), []
    gs = sorted({g for b, v in pairs for g, _ in b['toks'] if v.get(g) and g not in skip})
    for _ in range(n):
        sh = gs[:]; rng.shuffle(sh); mp = dict(zip(gs, sh))
        new = [(b, {g: (v.get(mp[g]) or next(u[mp[g]] for _, u in pairs if u.get(mp[g]))) for g in gs if v.get(g)}) for b, v in pairs]
        res.append(evaluate(new)[0])
    return sorted(res)

def report(name, pairs, skip):
    h, t, hg, tg, miss = evaluate(pairs, skip)
    print(f'{name}: tokens {h}/{t}; distinct groups placed at least once {hg}/{tg}')
    if t:
        c = control(pairs, skip)
        print(f'   control (200): median {c[100]}, 95th {c[189]}, max {c[-1]}; at or above the measure: {sum(x >= h for x in c)}')
    for m in miss: print('   miss', *m)

def dump(bl, cuts):
    for b, c in zip(bl, cuts):
        print(b['letter'], ' '.join(f"{g}={b['text'][c[i]:c[i + 1]] or '-'}" for i, (g, _) in enumerate(b['toks'])))

if __name__ == '__main__':
    S = HERE + '/src/'
    mode = sys.argv[1]
    if mode == 'synthetic':
        rng = random.Random(1); syl = [a + e for a in 'bcdfglmnprst' for e in 'aeiou'] + ['']
        k = {str(100 + i): s for i, s in enumerate(syl)}; bl = []
        for _ in range(90):
            gs = [rng.choice(list(k)) for _ in range(rng.randint(1, 5))]; tx = ''.join(k[g] for g in gs)
            bl.append(dict(letter='S', toks=[(g, 0) for g in gs], runs=[tx], text=tx, own=[0] * len(tx)))
        s, c = fit(bl[:60], 4, 60); K = {g: v[0] for g, v in key_of(bl[:60], c).items()}
        print('true values', sum(K[g] == k[g] for g in K), '/', len(K)); report('synthetic', [(b, K) for b in bl[60:]], ()); sys.exit()
    BL = blocks(S + 'letters_BC_1705_1706.txt') + blocks(S + 'letter_D_1706.txt', 'D')
    A = blocks(S + 'letter_A_1697.txt')
    if mode == 'heldout':
        tr = [b for b in BL if b['letter'] in 'BD']; te = [b for b in BL if b['letter'] == 'C']
        s, c = fit(tr); K = key_of(tr, c)
        t2 = {g: v for g, (v, n, m) in K.items() if n >= 2 and n == m}
        t1 = {g: v for g, (v, n, m) in K.items() if g not in t2}
        print('code B: training blocks', len(tr), 'held-out blocks', len(te), 'joint', round(s, 1), 'groups', len(K), 'tier 2', len(t2))
        report('PRIMARY tier 2 without 224', [(b, t2) for b in te], ('224',))
        report('tier 2 with 224', [(b, t2) for b in te], ())
        report('tier 1', [(b, t1) for b in te], ('224',))
        pairs = []
        for j in range(len(A)):
            tr = A[:j] + A[j + 1:]; s, c = fit(tr)
            pairs.append((A[j], {g: v for g, (v, n, m) in key_of(tr, c).items()}))
        print('code A: blocks', len(A)); report('leave-one-block-out', pairs, ())
    if mode == 'full':
        for nm, b in (('B', BL), ('A', A)):
            s, c = fit(b); print('== code', nm, 'joint', round(s, 1), 'tokens', sum(len(x['toks']) for x in b)); dump(b, c)
