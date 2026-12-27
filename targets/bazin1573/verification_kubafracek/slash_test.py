"""What stands in the print at the two slash signs, on all eight pages, with the EXISTING transcription and key
(kept since 25 Dec 2026 in ../main_files_before_2026-12-25/; unchanged). The slashes take no part in the alignment.
A slash is counted when the letter sign before it and the one after it both agree with the print; the printed letters
between those two are then the letters of the slash ('-' = none). Control: neighbouring letter signs without a slash.
Run: python -I -B slash_test.py"""
import collections, pathlib, re, sys, unicodedata
import numpy as np
sys.stdout.reconfigure(encoding='utf8')
T = pathlib.Path(__file__).resolve().parent.parent
def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe'))
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('v', 'u'))
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (T / 'main_files_before_2026-12-25/key_bazin1573.tsv').read_text(encoding='utf-8').splitlines() if l.startswith('G')}
P = ''.join(norm(re.sub(r'\((Miendzyrzec|Sroda|Königsberg)\)', '', l)) for l in
            (T / 'print_check/noailles1867_print.txt').read_text(encoding='utf-8').splitlines() if l[:1] not in '#[')
Pn = np.array([ord(c) for c in P]); m = len(P); J = np.arange(m + 1)
pages = collections.defaultdict(list)
for l in (T / 'main_files_before_2026-12-25/pp191_198_transcription.txt').read_text(encoding='utf-8').splitlines():
    a = re.match(r'(p\d+)(\.\w+) (.*)', l)
    if a: pages[a[1]] += [(a[1], t) for t in re.findall(r'\{[^}]*\}|<[^>]*>|G\d\d|\?', a[3])]
seq = [x for p in ('p191', 'p192', 'p195', 'p196', 'p193', 'p194', 'p197', 'p198') for x in pages[p]]
let, cheap, sign = [], set(), {}
for k, (p, t) in enumerate(seq):
    if t[0] == '<': cheap.add(len(let))
    elif t[0] == '{': let += [(k, c) for c in norm(t)]
    elif t == '?': let.append((k, '?'))
    elif KEY[t] and KEY[t] != 'null': sign[k] = len(let); let.append((k, KEY[t]))
n = len(let); B = np.zeros((n + 1, m + 1), np.int8); B[0] = 2; D = -0.001 * J
for i in range(1, n + 1):
    c = let[i - 1][1]; s = np.zeros(m) if c == '?' else np.where(Pn == ord(c), 2, -1)
    diag = np.full(m + 1, -1e9); diag[1:] = D[:-1] + s
    up = D - 1; E = np.maximum(diag, up); b = np.where(diag >= up, 0, 1)
    g = 0.1 if i in cheap else 1.0
    F = np.maximum.accumulate(E + g * J) - g * J
    b[F > E + 1e-9] = 2; B[i] = b; D = F
j = int(D.argmax()); i = n; at = [-1] * n
while i > 0:
    if B[i, j] == 0: i -= 1; j -= 1; at[i] = j
    elif B[i, j] == 1: i -= 1
    else: j -= 1
ok = {k: at[x] for k, x in sign.items() if at[x] >= 0 and P[at[x]] == let[x][1]}
print('letter signs', len(sign), 'agreeing', len(ok))
for G in ('G02', 'G01'):
    tot = collections.Counter()
    for p in ('p191', 'p192', 'p193', 'p194', 'p195', 'p196', 'p197', 'p198'):
        ks = [k for k, x in enumerate(seq) if x == (p, G)]
        c = collections.Counter(P[ok[k - 1] + 1: ok[k + 1]] or '-' for k in ks if k - 1 in ok and k + 1 in ok)
        tot += c; print(G, p, 'signs', len(ks), 'testable', sum(c.values()), c.most_common(5))
    print(G, 'all', sum(tot.values()), tot.most_common(8))
c = collections.Counter(P[ok[k] + 1: ok[k + 1]] or '-' for k in ok if k + 1 in ok)
print('control, no slash', sum(c.values()), 'c:', c['c'], c.most_common(4))
