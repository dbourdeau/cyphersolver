"""Held-out test: shape_values.tsv (frozen on pp. 191-192, unchanged) applied to the blind transcription of pp. 193-194.

1. Agreement of the decode with the print (../print_check/noailles1867_print.txt), slashes left out, against
   - 100 shuffles of all values over the shapes, and 100 shuffles inside groups of 6 shapes of like frequency (seed 1573),
     each aligned again in the same way;
   - the existing transcription with the existing key on the same lines.
2. Each sign tested from its neighbours only, as in print_test.py: heldout_shapes.tsv.
3. Existing transcription (G codes) against the own one, pairing costs learned from pairs.tsv (pp. 191-192) only:
   heldout_pairs.tsv, heldout_differences.tsv (print as referee), heldout_line_map.tsv; the '?' of the existing file:
   heldout_question_marks.tsv.
Run: python -I -B heldout_test.py"""
import collections, pathlib, random, re, sys, unicodedata
import numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import compare as cmp
sys.stdout.reconfigure(encoding='utf8')
PAGES = ('193', '194')
val = {}
for l in (H / 'shape_values.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    a = l.split('\t'); val[a[0]] = a[3] if a[3] != 'null' else ''
KEY = {l.split('\t')[0]: l.split('\t')[1].replace('null', '') for l in (H.parent / 'main_files_before_2026-12-25/key_bazin1573.tsv').read_text(encoding='utf-8').splitlines() if l.startswith('G')}
def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe'))
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('v', 'u'))
P, pw, words, ppage, page = [], [], [], [], None
for l in (H.parent / 'print_check/noailles1867_print.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'\[p\. (\d+)\]', l)
    if m: page = int(m[1])
    if m or l.startswith('#') or page is None: continue
    for w in re.findall(r"[^\s'’\-]+", re.sub(r'\((Miendzyrzec|Sroda|Königsberg)\)', '', l)):
        if norm(w): P += norm(w); pw += [len(words)] * len(norm(w)); words.append(w); ppage.append(page)
Pn = np.array([ord(c) for c in P])
clean = lambda t: t.replace('^', '').rstrip('?')
def own_tokens():
    out = []
    for p in PAGES:
        for l in (H / f'blind_transcription_p{p}.txt').read_text(encoding='utf-8').splitlines():
            i, r = l.split(' ', 1)
            for part in re.split(r'(\|[^|]*\|)', r):
                if part.startswith('|'): out.append((i, part.strip('|'), 'C' if len(part.split()) > 2 or part.startswith('|grandeur') else 'W'))
                else: out += [(i, t, 'S') for t in part.split()]
    return out
def letters(toks, value):
    let, cheap = [], set()
    for k, (i, t, kind) in enumerate(toks):
        if kind == 'C': let += [(k, c) for c in norm(t)]; continue
        b = clean(t)
        if kind == 'W' or b in ('X', '~', ''): cheap.add(len(let)); continue
        if b in ('/', '//', 'G01', 'G02'): continue
        let += [(k, c) for c in value.get(b, '')]
    return let, cheap
def align(let, cheap):
    n, m = len(let), len(P); B = np.zeros((n + 1, m + 1), np.int8); J = np.arange(m + 1)
    D = -0.001 * J; B[0] = 2; eq = {c: np.where(Pn == ord(c), 2, -1) for c in set(P) | {c for _, c in let}}
    for i in range(1, n + 1):
        diag = np.full(m + 1, -1e9); diag[1:] = D[:-1] + eq[let[i - 1][1]]
        up = D - 1; E = np.maximum(diag, up); b = np.where(diag >= up, 0, 1); c = 0.1 if i in cheap else 1.0
        F = np.maximum.accumulate(E + c * J) - c * J; b[F > E + 1e-9] = 2; B[i] = b; D = F
    j = int(D.argmax()); i = n; at = [-1] * n
    while i > 0:
        if B[i, j] == 0: i -= 1; j -= 1; at[i] = j
        elif B[i, j] == 1: i -= 1
        else: j -= 1
    return at
def agree(toks, value):
    let, cheap = letters(toks, value); at = align(let, cheap)
    s = [x for x, (k, c) in enumerate(let) if toks[k][2] == 'S']
    return let, at, len(s), sum(at[x] >= 0 and P[at[x]] == let[x][1] for x in s)
toks = own_tokens(); let, at, n, g = agree(toks, val)
used = [at[x] for x in range(len(let)) if at[x] >= 0]
if __name__ == '__main__':
    print(f'frozen values: {g} of {n} decoded letters agree with the print = {g/n:.4f}; print pages {ppage[pw[min(used)]]}-{ppage[pw[max(used)]]}')
    for p in PAGES:
        xs = [x for x, (k, c) in enumerate(let) if toks[k][2] == 'S' and toks[k][0][1:4] == p]
        a = sum(at[x] >= 0 and P[at[x]] == let[x][1] for x in xs); print(f'   p. {p}: {a} of {len(xs)} = {a/len(xs):.4f}')
    # controls: the print is cut to the stretch in question (plus 400 letters each side) so that 200 alignments are quick; the frozen values are run on the same cut
    lo, hi = max(0, min(used) - 400), max(used) + 400; keepP, keepN = P, Pn; P, Pn = P[lo:hi], Pn[lo:hi]
    g2 = agree(toks, val)
    cnt = collections.Counter(clean(t) for _, t, k in toks if k == 'S'); S = sorted(val, key=lambda s: (-cnt[s], s)); rnd = random.Random(1573)
    for name, size in (('all values shuffled', len(S)), ('shuffled in groups of 6 of like frequency', 6)):
        R = []
        for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 100):
            v = {}
            for q in range(0, len(S), size):
                b = [val[s] for s in S[q:q + size]]; rnd.shuffle(b); v.update(zip(S[q:q + size], b))
            _, _, nn, gg = agree(toks, v); R.append(gg / nn)
        print(f'control, {name}: {len(R)} runs, mean {np.mean(R):.4f}, best {max(R):.4f} (frozen values, same cut: {g2[3]/g2[2]:.4f})')
    P, Pn = keepP, keepN
# single signs from their neighbours
good = [at[x] >= 0 and P[at[x]] == let[x][1] for x in range(len(let))]
span = collections.defaultdict(list)
for x, (k, c) in enumerate(let): span[k].append(x)
def context(k):
    a = k - 1
    while a >= 0 and toks[a][1] in ('/', '//'):
        if toks[a][1] == '//': return None if not span[a] else 0
        a -= 1
    z = k + 1
    while z < len(toks) and toks[z][1] == '/': z += 1
    if a < 0 or z >= len(toks) or not span[a] or not span[z] or not all(good[x] for x in span[a] + span[z]): return None
    s = ''.join(P[at[span[a][-1]] + 1: at[span[z][0]]]); return s if len(s) <= 3 else None
C = [context(k) if toks[k][2] == 'S' else None for k in range(len(toks))]
def printed_lines():
    d = {}
    for i in dict.fromkeys(t[0] for t in toks):
        xs = [x for x in range(len(let)) if toks[let[x][0]][0] == i]; mm = [at[x] for x in xs if good[x]]
        d[i] = (len(xs), len(mm), ' '.join(words[pw[min(mm)]: pw[max(mm)] + 1]) if mm else '-')
    return d
def pairs():
    A = collections.defaultdict(list); where = {}
    for k, (i, t, kind) in enumerate(toks):
        if kind == 'C': continue
        A[i].append('W:' + cmp.words(t) if kind == 'W' else t); where[i, len(A[i]) - 1] = k
    T = cmp.theirs(); N, R = collections.Counter(), collections.Counter()
    for l in (H / 'pairs.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        a = l.split('\t')
        if a[1] != 'none' and a[2] != '-' and a[3] != '-': N[cmp.base(a[4]), a[5]] += 1; R[cmp.base(a[4])] += 1
    Pc = cmp.cost(N, R); U = cmp.usual(N, R); M, sc, res = {}, {}, {}
    for i in A:
        s = sorted(((sum(x is not None and y is not None and U.get(cmp.base(A[i][x])) == T[t][y] for x, y in cmp.align(A[i], T[t], Pc)), t)
                    for t in T if T[t] and t[:4] == i[:4]), reverse=True)
        sc[i] = s[:2]; M[i] = s[0][1] if s[0][0] >= .5 * len(A[i]) else None
        res[i] = cmp.align(A[i], T[M[i]], Pc) if M[i] else [(x, None) for x in range(len(A[i]))]
    return A, T, M, sc, res, U, where
def w(name, rows): (H / name).write_text('\n'.join('\t'.join(map(str, r)) for r in rows) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    own = collections.defaultdict(collections.Counter)
    for k, t in enumerate(toks):
        if C[k] is not None and not t[1].endswith('?') and t[1] not in ('X', '~'): own[t[1]][C[k] or '-'] += 1
    rows = [('own shape', 'frozen value', 'places with both neighbours sure', 'print agrees', 'printed letters')]; tot = ok = 0
    for s in sorted(own, key=lambda s: (-sum(own[s].values()), s)):
        q = sum(own[s].values()); v = 'c' if s == '//' else '' if s == '/' else val.get(s)
        a = own[s][v or '-'] if v is not None else 0; rows.append((s, 'none' if v is None else v or 'null', q, a, ' '.join(f'{x}:{y}' for x, y in own[s].most_common(6))))
        if s not in ('/', '//') and v is not None: tot += q; ok += a
    w('heldout_shapes.tsv', rows); print(f'signs with both neighbours sure: {ok} of {tot} have the frozen value in the print = {ok/tot:.4f}')
    print('//', dict(own['//'].most_common(4)), ' /', dict(own['/'].most_common(3)))
    w('heldout_print_lines.tsv', [('own line', 'letters', 'agreeing', 'printed text')] + [(i, *v) for i, v in printed_lines().items()])
    A, T, M, sc, res, U, where = pairs()
    w('heldout_line_map.tsv', [('own line', 'their line', 'best and second-best line (usual pairs shared)')] + [(i, M[i] or 'none', ' '.join(f'{t}:{c}' for c, t in sc[i])) for i in A])
    print('lines without a counterpart:', [i for i in A if not M[i]]); print('their lines not used:', [t for t in T if t[1:4] in PAGES and t not in M.values()])
    rows = [('line', 'their_line', 'pos_own', 'pos_theirs', 'own', 'theirs', 'usual')]; diff = [('line', 'place', 'own sign', 'own value', 'existing label', 'its key value', 'printed letters there', 'agrees with the print')]
    tot = collections.Counter(); D = collections.Counter(); Q = [('existing line', 'place there', 'own line', 'own signs in the same gap', 'their frozen values', 'state')]
    for i in A:
        for x, y in res[i]:
            a = A[i][x] if x is not None else '-'; b = T[M[i]][y] if y is not None else '-'; u = U.get(cmp.base(a), '-') if a != '-' else '-'
            rows.append((i, M[i] or 'none', x + 1 if x is not None else '-', y + 1 if y is not None else '-', a, b, u)); k = where.get((i, x))
            if b == '?':
                q = z0 = z1 = res[i].index((x, y))      # the own signs that stand in the same gap between two paired signs
                gap = lambda z: res[i][z][0] is None or res[i][z][1] is None or T[M[i]][res[i][z][1]] == '?'
                while z0 and gap(z0 - 1): z0 -= 1
                while z1 + 1 < len(res[i]) and gap(z1 + 1): z1 += 1
                g = [A[i][e] for e, _ in res[i][z0:z1 + 1] if e is not None and A[i][e] not in ('~', 'X')]
                st = 'open' if not g else 'doubtful' if all(e.endswith('?') for e in g) else 'read from the shape'
                Q.append((M[i], y + 1, i, ' '.join(g) or '-', ' '.join('c' if e == '//' else val.get(clean(e), '?') or 'null' for e in g) or '-', st))
            if not M[i]: tot['line absent'] += a != '~'; continue
            if a == '~': continue
            tot['same' if b == u else 'only own' if b == '-' else 'only existing' if a == '-' else 'existing ?' if b == '?' else 'other'] += 1
            if a == '-' or not b.startswith('G') or b == u or a.endswith('?') or a == 'X' or a[:2] == 'W:': continue
            o = 'c' if a == '//' else val.get(a, 'no value'); t = KEY[b]; c = C[k]
            r = 'not testable' if c is None else {(1, 1): 'both', (1, 0): 'own', (0, 1): 'existing', (0, 0): 'neither'}[int(o == c), int(t == c)]
            D[r] += 1; diff.append((i, x + 1, a, o or 'null', b, t or 'null', '' if c is None else c or '-', r))
    w('heldout_pairs.tsv', rows); w('heldout_differences.tsv', diff); w('heldout_question_marks.tsv', Q)
    print('signs:', dict(tot)); print('differences:', sum(D.values()), dict(D)); print("'?' of the existing file:", len(Q) - 1, dict(collections.Counter(q[-1] for q in Q[1:])))
    e = [(t, x[2:] if x[:2] == 'W:' else x, 'W' if x[:2] == 'W:' else 'S') for t in T if t[1:4] in PAGES for x in T[t]]
    _, _, n2, g3 = agree(e, KEY); print(f'existing transcription with the existing key, same pages: {g3} of {n2} letters agree = {g3/n2:.4f}')
