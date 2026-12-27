"""Compare pp. 191-198 of bazin1573 with the letter as printed by Noailles in 1867. Protocol: PROTOCOL.md (hashed first).

    python3 -I -B targets/bazin1573/print_check/align_print.py            # needs a C compiler (cc); prints the figures
    python3 -I -B targets/bazin1573/print_check/align_print.py --write    # also writes the four .tsv files

    python3 -I -B targets/bazin1573/print_check/align_print.py --main     # the figures for the main files as they are now

Without --main it reads the key and transcription it was made for (23 Dec 2026), kept since 25 Dec 2026 in
../main_files_before_2026-12-25/; the .tsv files here belong to those. Reads only, changes neither. Without a C compiler
a slower numpy copy of align_print.c is used (added 25 Dec 2026).
"""
import random, re, shutil, subprocess, sys, tempfile, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = '--main' in sys.argv
if MAIN and '--write' in sys.argv: sys.exit('--write is for the files of 23 Dec 2026 only')
SRC = HERE.parent if MAIN else HERE.parent / 'main_files_before_2026-12-25'
ORDER = ['p191', 'p192', 'p195', 'p196', 'p193', 'p194', 'p197', 'p198']
CHAFF = {'quintus', 'Quintus', 'subsistet', 'melius', 'donec', 'tutum', 'totum', 'sit', 'perfectum', 'Quod', 'nihil'}
FUNCTION = set('le la les l de du des d a au aux et en que qui ce ledict dudict audict ladicte'.split())
# value read off after the run, used only for the "found" column of cover_words.tsv
FOUND = {'may': 'uostre uos', 'maie': 'uostre', 'maia': 'uostre', 'Januier': 'maieste maiestes', 'Juno': 'uous',
         'docetur': 'docteur', 'rhetor': 'protee', 'steterit': 'protee', 'cur': 'empereur', 'fortitudo': 'roy',
         'atque': 'palatin', 'adhuc': 'moscouie moscouite', 'nonne': 'poloigne'}
VALUE = {'may': 'Vostre (Vos)', 'maie': 'Vostre', 'maia': 'Vostre', 'Januier': 'Majesté(s)', 'Juno': 'vous',
         'docetur': 'le Docteur = king of Denmark (Noailles, p. 478 n. 1)', 'rhetor': 'le Protée = duke of Prussia (same note)',
         'steterit': 'le Protée = duke of Prussia', 'cur': "l'Empereur", 'fortitudo': 'le roy (de Pologne)',
         'atque': 'palatin (de Cracovie)', 'adhuc': '(duc de la) Moscovie / Moscovite', 'nonne': 'Poloigne'}


def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe'))
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('v', 'u'))


KEY = {}
for l in (SRC / 'key_bazin1573.tsv').read_text(encoding='utf-8').splitlines():
    if not l.startswith('#'):
        c = l.split('\t')
        KEY[c[0]] = c[1]          # one sign can stand for two letters (main files since 25 Dec 2026)
letters, words, page = [], [], None            # printed letters as (letter, word index); words as (word, page)
for l in (HERE / 'noailles1867_print.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'\[p\. (\d+)\]', l)
    if m: page = int(m[1])
    if m or l.startswith('#'): continue
    for w in re.findall(r"[^\s'’\-]+", re.sub(r'\((Miendzyrzec|Sroda|Königsberg)\)', '', l)):
        if norm(w):
            letters += [(ch, len(words)) for ch in norm(w)]
            words.append((w, page))
PRINT = ''.join(c for c, _ in letters)
pages = defaultdict(list)
for l in (SRC / 'pp191_198_transcription.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'(p\d+)(\.\w+) (.*)', l)
    if m: pages[m[1]].append((m[1] + m[2], re.findall(r'\{[^}]*\}|<[^>]*>|G\d\d|\?', m[3])))
let, cover, lines = [], defaultdict(list), []  # decoded letters (line, kind, sign, letter); cover words by position
for p in ORDER:
    for line, toks in pages[p]:
        lines.append(line)
        for t in toks:
            if t[0] == '{': let += [(line, 'clear', c, c) for c in norm(t)]
            elif t[0] == '<':
                if t[1:-1] not in CHAFF: cover[len(let)].append((line, t[1:-1]))
            elif t == '?': let.append((line, 'unread', '?', '?'))
            elif KEY[t]: let += [(line, 'sign', t, c) for c in KEY[t]]
S = ''.join(x[3] for x in let)


def align_numpy(C, F, P):
    """align_print.c in numpy: same scores and the same order of choice at a tie."""
    import numpy as np
    m, n = len(C), len(P)
    J, Pn = np.arange(n + 1, dtype=np.float64), np.frombuffer(P.encode(), np.uint8)
    T, SK = np.zeros((m + 1, n + 1), np.uint8), {}
    a = None
    for i in range(m + 1):
        if i:
            up = a - 1
            dg = np.full(n + 1, -1e9)
            dg[1:] = a[:-1] + (0 if C[i - 1] == '?' else np.where(Pn == ord(C[i - 1]), 2, -1))
            E, k = np.maximum(dg, up), np.where(dg >= up, 1, 2)
        else:
            E, k = np.full(n + 1, -1e9), np.zeros(n + 1, int)
            E[0] = 0
        b = np.maximum.accumulate(E + J) - J
        k = np.where(b > E + 1e-6, 3, k)
        T[i] = k
        if F[i] == '1':
            g, s = b.copy(), np.zeros(n + 1, np.uint8)
            for l in range(1, 61):
                q = g[:-l] - 0.1 * l
                up = q > b[l:] + 1e-4
                b[l:][up] = q[up]
                s[l:][up] = l
            SK[i] = s
        a = b
    i, j, M, S0, S1 = m, n, [-1] * (m + 1), [-1] * (m + 1), [-1] * (m + 1)
    while i or j:
        if S0[i] < 0 and i in SK and SK[i][j]:
            S1[i] = j
            j -= int(SK[i][j])
            S0[i] = j
        k = T[i, j]
        if k == 1:
            i, j = i - 1, j - 1
            M[i] = j
        elif k == 2: i -= 1
        elif k == 3: j -= 1
        else: break
    return [(x, M[x], S0[x], S1[x]) for x in range(m + 1)]


with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    flags = ''.join('1' if i in cover else '0' for i in range(len(let) + 1))
    if shutil.which('cc'): subprocess.run(['cc', '-O2', '-o', d / 'a', HERE / 'align_print.c'], check=True)
    (d / 'c').write_text(S); (d / 'p').write_text(PRINT)
    (d / 'f').write_text(flags)
    if shutil.which('cc'):
        out = subprocess.run([d / 'a', d / 'c', d / 'f', d / 'p'], capture_output=True, text=True, check=True).stdout
        rows = [tuple(map(int, l.split())) for l in out.splitlines()]
    else: rows = align_numpy(S, flags, PRINT)
M, SKIP = [r[1] for r in rows], [(r[2], r[3]) for r in rows]
good = [M[i] >= 0 and PRINT[M[i]] == S[i] for i in range(len(let))]
signs = [i for i in range(len(let)) if let[i][1] == 'sign']
print(f'printed letters {len(PRINT)}, words {len(words)}; letter signs {len(signs)}, '
      f'agreeing with the print {sum(good[i] for i in signs)} = {sum(good[i] for i in signs) / len(signs):.4f}')

# cover words
size, units, occ = Counter(w for _, w in letters), [], []
for i in sorted(cover):
    near = range(max(0, i - 12), min(len(let), i + 12))
    anchored = sum(good[j] for j in near) >= 12
    a, b = SKIP[i]
    n = Counter(letters[j][1] for j in range(a, b)) if a >= 0 else {}
    ws = [w for w in sorted(n) if 2 * n[w] >= size[w]]
    content = [norm(words[w][0]) for w in ws if norm(words[w][0]) not in FUNCTION]
    text, run = ' '.join(words[w][0] for w in ws), [c for _, c in cover[i]]
    occ.append((cover[i][0][0], run, anchored, content, text))
    if len(content) == len(run): units += [(c, v, anchored) for c, v in zip(run, content)]
    else: units.append(('+'.join(run), ' '.join(content), anchored))


def test(us):
    g, ag, tot = defaultdict(list), 0, 0
    for c, v, a in us:
        if a: g[c].append(v)
    for v in g.values():
        h = (len(v) + 1) // 2
        dev = Counter(x for x in v[:h] if x)
        if dev:
            best = dev.most_common(1)[0][0]
            tot += len(v) - h
            ag += sum(x == best for x in v[h:])
    return ag, tot


a, t = test(units)
random.seed(1573)
ctl = []
for _ in range(1000):
    k = [u[0] for u in units]
    random.shuffle(k)
    x, y = test([(c,) + u[1:] for c, u in zip(k, units)])
    ctl.append(x / max(y, 1))
print(f'cover words: {len(occ)} places, {sum(o[2] for o in occ)} anchored; test half {a}/{t} = {a / t:.3f}; '
      f'1000 permutations mean {sum(ctl) / 1000:.3f}, best {max(ctl):.3f}')
total, found, joint = Counter(), Counter(), defaultdict(Counter)
for line, run, anch, content, text in occ:
    for c in run:
        total[c] += 1
        found[c] += anch and any(v in content for v in FOUND.get(c, '').split())
g = defaultdict(list)
for c, v, x in units:
    if x: g[c].append(v)


def grade(c):
    v = g.get(c, [])
    if c not in VALUE: return 'open'
    best = sum(any(x == y for y in FOUND[c].split()) for x in v)
    return 'supported' if len(v) >= 3 and 3 * best >= 2 * len(v) else 'proposed'


# letter signs
one, dbl = defaultdict(Counter), defaultdict(Counter)
back = {M[i]: i for i in range(len(let)) if M[i] >= 0}
for i in signs:
    one[let[i][2]][PRINT[M[i]] if M[i] >= 0 else '-'] += 1
    if M[i] < 0 or sum(good[j] for j in range(max(0, i - 6), min(len(let), i + 7)) if j != i) < 8: continue
    j, v = M[i], PRINT[M[i]]
    for k in (j - 1, j + 1):     # one sign for a printed double letter: the twin is not matched by an equal letter
        if 0 <= k < len(PRINT) and PRINT[k] == PRINT[j] and letters[k][1] == letters[j][1] \
                and (k not in back or S[back[k]] != PRINT[j]): v = PRINT[j] * 2
    dbl[let[i][2]][v] += 1
quest = [c for c in sorted(one) if len(KEY[c]) == 1 and max((x for x in one[c] if x != '-'), key=lambda x: one[c][x], default='-') != KEY[c]]
print('letter signs whose key value is not the most frequent printed letter:', ' '.join(quest))
for c in ('G16', 'G50', 'G19', 'G17'): print(c, KEY[c], sum(dbl[c].values()), dbl[c].most_common(4))

if '--write' in sys.argv:
    def write(name, head, rs):
        (HERE / name).write_text(head + ''.join('\t'.join(map(str, r)) + '\n' for r in rs), encoding='utf-8')
    write('cover_words.tsv', '# Cover words of pp. 191-198 against the print. found = places where the printed words at that '
          'spot contain the value. Grades: PROTOCOL.md, rule 7.\n# word\toccurrences\tfound\tgrade\tvalue\n',
          [(c, total[c], found[c], grade(c), VALUE.get(c, '-')) for c in sorted(total, key=lambda c: (-total[c], c))])
    write('cover_places.tsv', '# line\tcover words\tanchored\tprinted words skipped there\n',
          [(l, ' '.join(r), 'yes' if x else 'no', t or '-') for l, r, x, _, t in occ])
    write('letter_signs.tsv', '# Every letter sign against the print. all = aligned places, letter by letter (rule 8). '
          'anchored = places with 8 of 12 neighbours right, doubles counted as one value.\n'
          '# code\tkey value\tplaces\tshare agreeing\tall\tanchored\n',
          [(c, KEY[c], sum(one[c].values()), f'{one[c][KEY[c]] / sum(one[c].values()):.3f}',
            ' '.join(f'{x}:{n}' for x, n in one[c].most_common(5)),
            ' '.join(f'{x}:{n}' for x, n in dbl[c].most_common(5))) for c in sorted(one)])
    rs, idx = [], defaultdict(list)
    for i, x in enumerate(let): idx[x[0]].append(i)
    for l in lines:
        ii = idx[l]; mm = [M[i] for i in ii if M[i] >= 0]; sg = [i for i in ii if let[i][1] == 'sign']
        if not mm: rs.append((l, '-', '-', '-')); continue
        w0, w1 = letters[min(mm)][1], letters[max(mm)][1]
        rs.append((l, words[w0][1], f'{sum(good[i] for i in sg)}/{len(sg)}', ' '.join(w for w, _ in words[w0:w1 + 1])))
    write('line_alignment.tsv', '# Lines in the order of the print. First and last word may be shared with the next line.\n'
          '# line\tprinted page\tletter signs agreeing\tprinted text\n', rs)
