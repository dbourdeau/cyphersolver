"""Own signs of pp. 191-192 against the printed letter (../print_check/noailles1867_print.txt, pp. 475-479).
Run after shape_values.tsv and decode_own.txt were frozen; nothing in them is changed here.

The decode (values of shape_values.tsv; slashes left out) is aligned with the print. The letter of ONE sign is then read
from its neighbours only: if the sign before and the sign after agree with the print, its letter is whatever printed
letters stand between them ('' = none). So the sign's own value does not decide it.
Also writes differences.tsv (each differing place, print as referee) and print_shapes.tsv (letters per own shape), print_split.tsv (mixed G labels, shape by letter, permutation test:
own shapes shuffled 10,000 times over the places of the same G label), print_lines.tsv (printed text of each line).
Run: python -I -B print_test.py"""
import collections, pathlib, random, re, sys, unicodedata
import numpy as np
sys.stdout.reconfigure(encoding='utf8')
H = pathlib.Path(__file__).resolve().parent
val = {}
for l in (H / 'shape_values.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    a = l.split('\t'); val[a[0]] = a[3] if a[3] != 'null' else ''
def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe'))
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('v', 'u'))
page, P, pw, words = None, [], [], []
for l in (H.parent / 'print_check/noailles1867_print.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'\[p\. (\d+)\]', l)
    if m: page = int(m[1])
    if m or l.startswith('#') or page > 479: continue
    for w in re.findall(r"[^\s'’\-]+", re.sub(r'\((Miendzyrzec|Sroda|Königsberg)\)', '', l)):
        if norm(w):
            P += norm(w); pw += [len(words)] * len(norm(w)); words.append(w)
Pn = np.array([ord(c) for c in P])
toks = []                                  # (line, sign, kind)
for p in ('191', '192'):
    for l in (H / f'blind_transcription_p{p}.txt').read_text(encoding='utf-8').splitlines():
        i, r = l.split(' ', 1)
        for part in re.split(r'(\|[^|]*\|)', r):
            if part.startswith('|'): toks.append((i, part, 'W'))
            else: toks += [(i, t, 'S') for t in part.split()]
let = []; cheap = set()                    # (token index, letter)
for k, (i, t, kind) in enumerate(toks):
    b = t.replace('^', '').rstrip('?')
    if kind == 'W' or b in ('X', '~', ''): cheap.add(len(let)); continue
    if b in ('/', '//'): continue
    let += [(k, c) for c in val.get(b, '')]
n, m = len(let), len(P)
B = np.zeros((n + 1, m + 1), np.int8); J = np.arange(m + 1)
g = lambda i: 0.1 if i in cheap else 1.0
D = -0.001 * J                             # the letter may start anywhere
B[0] = 2
for i in range(1, n + 1):
    diag = np.full(m + 1, -1e9); diag[1:] = D[:-1] + np.where(Pn == ord(let[i - 1][1]), 2, -1)
    up = D - 1; E = np.maximum(diag, up); b = np.where(diag >= up, 0, 1)
    c = g(i); F = np.maximum.accumulate(E + c * J) - c * J
    b[F > E + 1e-9] = 2; B[i] = b; D = F
j = int(D.argmax()); i = n; at = [-1] * n
while i > 0:
    if B[i, j] == 0: i -= 1; j -= 1; at[i] = j
    elif B[i, j] == 1: i -= 1
    else: j -= 1
good = [at[x] >= 0 and P[at[x]] == let[x][1] for x in range(n)]
print('letters decoded', n, 'agreeing with the print', sum(good), round(sum(good) / n, 4))
span = collections.defaultdict(list)       # token -> its letters
for x, (k, c) in enumerate(let): span[k].append(x)
def context(k):
    """printed letters between the neighbours of token k, or None if a neighbour does not agree with the print"""
    a = k - 1
    while a >= 0 and toks[a][2] == 'S' and toks[a][1] in ('/',): a -= 1
    z = k + 1
    while z < len(toks) and toks[z][2] == 'S' and toks[z][1] in ('/',): z += 1
    if a < 0 or z >= len(toks) or not span[a] or not span[z]: return None
    if not all(good[x] for x in span[a] + span[z]): return None
    s = ''.join(P[at[span[a][-1]] + 1: at[span[z][0]]])
    return s if len(s) <= 3 else None
C = [context(k) if toks[k][2] == 'S' else None for k in range(len(toks))]
own = collections.defaultdict(collections.Counter)
for k, t in enumerate(toks):
    if C[k] is not None and not t[1].endswith('?'): own[t[1].replace('^', '')][C[k] or '-'] += 1
R = ['own shape\tvalue from the ciphertext\tplaces with both neighbours sure\tprint agrees\tprinted letters']
for s in sorted(own, key=lambda s: -sum(own[s].values())):
    q = sum(own[s].values()); v = val.get(s) if s not in ('/', '//') else ''
    R.append(f"{s}\t{v or 'null'}\t{q}\t{own[s][v or '-']}\t" + ' '.join(f'{x}:{y}' for x, y in own[s].most_common(6)))
(H / 'print_shapes.tsv').write_text('\n'.join(R) + '\n', encoding='utf-8')
# control for '//': two neighbouring signs with no slash between them
ctl = collections.Counter()
for k in range(len(toks) - 1):
    if span[k] and span[k + 1] and all(good[x] for x in span[k] + span[k + 1]):
        ctl[''.join(P[at[span[k][-1]] + 1: at[span[k + 1][0]]]) or '-'] += 1
print("'//':", own['//'].most_common(5), " '/':", own['/'].most_common(5)); print('no sign between:', ctl.most_common(5))
# mixed G labels
num = collections.Counter(); key = {}
for k, (i, t, kind) in enumerate(toks):
    num[i] += 1; q = int(i.split('.')[1]) + (9 if i.startswith('p191') else 0); key[f'{i[:4]}.{q:02d}', num[i]] = k
place = collections.defaultdict(list)
for l in (H / 'pairs.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    a = l.split('\t')
    if a[1] == 'none' or a[2] == '-' or not a[5].startswith('G'): continue
    k = key[a[0], int(a[2])]
    assert toks[k][2] == 'W' or toks[k][1] == a[4], (a, toks[k])
    if C[k] is not None and not a[4].endswith('?'): place[a[5]].append((a[4].replace('^', ''), C[k] or '-'))
def stat(s, l):
    t = collections.defaultdict(collections.Counter)
    for x, y in zip(s, l): t[x][y] += 1
    return sum(max(c.values()) for c in t.values())      # places right if each shape has one letter
R = ['G label\tplaces\tbest single letter\tone letter per own shape\tbest of 10000 shuffles\tshuffles reaching it\tletters per shape']
rnd = random.Random(1573)
for G in sorted(place):
    c = collections.Counter(s for s, _ in place[G]); L = [(s, x) for s, x in place[G] if c[s] >= 4]
    if len({s for s, _ in L}) < 2: continue
    s = [x[0] for x in L]; l = [x[1] for x in L]; r = stat(s, l); sh = []
    for _ in range(10000): rnd.shuffle(s); sh.append(stat(s, l))
    d = collections.defaultdict(collections.Counter)
    for x, y in L: d[x][y] += 1
    R.append(f'{G}\t{len(L)}\t{max(collections.Counter(l).values())}\t{r}\t{max(sh)}\t{sum(x >= r for x in sh)}\t'
             + ' | '.join(f"{x} = {' '.join(f'{a}:{b}' for a, b in d[x].most_common(3))}" for x in sorted(d, key=lambda x: -sum(d[x].values()))))
(H / 'print_split.tsv').write_text('\n'.join(R) + '\n', encoding='utf-8')
R = ['own line\tletters\tagreeing\tprinted text']
for i in dict.fromkeys(t[0] for t in toks):
    xs = [x for x in range(n) if toks[let[x][0]][0] == i]; mm = [at[x] for x in xs if good[x]]
    R.append(f"{i}\t{len(xs)}\t{len(mm)}\t{' '.join(words[pw[min(mm)]: pw[max(mm)] + 1]) if mm else '-'}")
(H / 'print_lines.tsv').write_text('\n'.join(R) + '\n', encoding='utf-8')
# every difference between the two transcriptions, with the print as referee (letters from the neighbours, as above)
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (H.parent / 'main_files_before_2026-12-25/key_bazin1573.tsv').read_text(encoding='utf-8').splitlines() if l.startswith('G')}
T = collections.Counter(); R = ['line\tplace\town sign\town value\texisting label\tits key value\tprinted letters there\tagrees with the print']
for l in (H / 'pairs.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    a = l.split('\t')
    if a[1] == 'none' or a[2] == '-' or not a[5].startswith('G') or a[5] == a[6] or a[4].endswith('?') or a[4] in ('X', '~'): continue
    k = key[a[0], int(a[2])]; o = val.get(a[4].replace('^', ''), ''); t = KEY[a[5]].replace('null', '')
    if a[4] == '//': o = ''
    if C[k] is None: w = 'not testable'
    else: w = {(1, 1): 'both', (1, 0): 'own', (0, 1): 'existing', (0, 0): 'neither'}[int(o == C[k]), int(t == C[k])]
    T[w] += 1; R.append('\t'.join([a[0], a[2], a[4], o or 'null', a[5], t or 'null', '' if C[k] is None else C[k] or '-', w]))
(H / 'differences.tsv').write_text('\n'.join(R) + '\n', encoding='utf-8')
print('differences', sum(T.values()), dict(T))
