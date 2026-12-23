"""Compare our blind transcription of R5516, R5519 and R5522 with Jakub Frackiewicz's sign lists and edition.
usage: python3 compare.py > results.txt
Reads letter_R*.txt (sign shapes), sign_values.tsv (shape -> value), differences.tsv (reasons) and his folder."""
import collections, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); HIS = os.path.join(HERE, '..', 'outside_KubaFracek_2026-12-16')
read = lambda *p: open(os.path.join(*p), encoding='utf-8').read().splitlines()
tsv = lambda *p: [l.split('\t') for l in read(*p) if l and l[0] != '#'][1:]
KEY = {r[0]: r[1] for r in tsv(HIS, 'key.tsv')}
NAMES = {'TIB': 'messertiberto', 'JAC': 'contejacomopiccinino', 'SIG': 'sigismondopandolfo', 'DUCA': 'ducademodena',
         'SVEN': 'lasignoriadevenetia', 'VEN': 'venetia', 'BRESSA': 'bressa', 'MARCHESE': 'marchesedemantoa', 'NON': 'non',
         'CHE': 'che', 'PERCHE': 'perche', 'QUANTO': 'quanto', 'COMO': 'como', 'DINARI': 'dinari', 'CAVALLI': 'cavalli', 'CRISTO': 'cristo'}
SHORT = {'ex': 'NON', 'DIN': 'DINARI', 'CAV': 'CAVALLI', 'XPO': 'CRISTO'}
plain = lambda w: w.lower().replace('v', 'u').replace('j', 'i').replace('y', 'i')


def his_signs(rec):
    out = []
    for line in read(HIS, f'signs_r{rec}.txt'):
        if not re.match(r'\d\d ', line): continue
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', line[3:]):
            s = t.rstrip('?'); v = KEY.get(s, 'UNK')
            v = ('CLEAR' if t[0] == '{' else 'NULLPASS' if t == '[null passage]' else 'HOLE' if t[0] == '[' else SHORT.get(s) or
                 (s if s in NAMES else 'NULL' if v[0] == '-' else v.replace('v', 'u')))
            if not (v == 'CLEAR' and out and out[-1][2] == v): out.append((line[:2], t if v != 'CLEAR' else v, v))
    return out


def our_signs(rec, before):
    value = {tuple(r[0].split(' ')): r[2 if before else 1] for r in tsv(HERE, 'sign_values.tsv')}
    toks = [(l[1:3], t) for l in read(HERE, f'letter_R{rec}.txt') if re.match(r'[LMN]\d\d:', l)
            for t in re.findall(r'<clear>.*?</clear>|\S+', l[4:])]
    first = lambda t: t.split('|')[0].rstrip('?')
    out = []; i = 0; inside = False
    while i < len(toks):
        line, t = toks[i]; n = 1; raw = t
        if t.startswith('<clear>'): raw = v = 'CLEAR'
        elif t in ('|', '.', ':', '{SUPER_MARK}'): i += 1; continue
        else:
            for n in (3, 2, 1):
                group = tuple(first(x[1]) for x in toks[i:i + n]); v = value.get(group)
                if n == 1: v = value.get((t,), v)
                if len(group) == n and v and v != '=': break
            else: v = 'HOLE'
            raw = ' '.join(x[1] for x in toks[i:i + n])
        i += n
        if inside: inside = not raw.startswith('CLUSTER4'); continue           # between the two note signs: null
        if raw.startswith('RING_4SPOKES'): inside = True; raw, v = 'RING_4SPOKES..', 'NULLPASS'
        for x in v.split('+'):
            if not (x == 'CLEAR' and out and out[-1][2] == x): out.append((line, raw, x))
    return out


def align(A, B):
    def score(a, b):
        if a == b: return 6 if a in ('CLEAR', 'NULLPASS') else 3
        return -6 if {a, b} & {'CLEAR', 'NULLPASS'} else 0 if 'HOLE' in (a, b) else -1
    n, m = len(A), len(B); S = [[-2 * j for j in range(m + 1)]]; P = [[2] * (m + 1)]
    for i in range(1, n + 1):
        S.append([-2 * i]); P.append([1])
        for j in range(1, m + 1):
            c = (S[i - 1][j - 1] + score(A[i - 1][2], B[j - 1][2]), S[i - 1][j] - 2, S[i][j - 1] - 2)
            S[i].append(max(c)); P[i].append(c.index(max(c)))
    out = []
    while n or m:
        p = P[n][m]
        out.append((A[n - 1] if p != 2 else ('', '', ''), B[m - 1] if p != 1 else ('', '', ''))); n -= p != 2; m -= p != 1
    return out[::-1]


def status(a, b):
    if 'CLEAR' in (a[2], b[2]): return 'clear' if a[2] == b[2] else 'clear-misaligned'
    if not a[2]: return 'ours-only'
    if not b[2]: return 'his-only'
    return 'agree' if a[2] == b[2] else 'our-hole' if b[2] == 'HOLE' else 'his-hole' if a[2] == 'HOLE' else 'differ'


def words(rec, pairs):
    """his cipher words, and the letters our reading gives in the same places (# = none)"""
    letters = lambda v: plain(NAMES.get(v, v if re.fullmatch('[a-z]{1,3}', v) else ''))
    his = ours = ''
    for a, b in pairs:
        h = letters(a[2]); his += h; ours += (letters(b[2]) + '#' * len(h))[:len(h)]
    text = re.sub(r'-\s+', '', ' '.join(l.split(' ', 1)[1] for l in read(HIS, 'edition.txt') if l.startswith(rec + '.')))
    pos = 0
    for w in re.split(r'[\s,;:.|]+', re.sub(r'\{[^}]*\}', ' ', text)):
        c = re.sub('[^a-z]', '', plain(re.sub(r'\[[^\]]*\]', '', re.sub(r'\[([a-z])<([a-z])\]', r'\2', w))))
        if c:
            k = his.find(c, pos)
            if k < 0 or k - pos > 12: yield w, c, 'unplaced'
            else: pos = k + len(c); yield w, c, ours[k:pos]


found = []; lists = []
for rec in ('5516', '5519', '5522'):
    A = his_signs(rec); n = sum(a[2] not in ('CLEAR', 'NULLPASS') for a in A); share = {}
    for before in (True, False):
        pairs = align(A, our_signs(rec, before)); share[before] = sum(status(*p) == 'agree' for p in pairs)
    W = list(words(rec, pairs)); bad = [w for w in W if w[1] != w[2]]
    print(f'R{rec}: same value {share[False]} of {n} signs ({share[False] / n:.1%}); same letters in {len(W) - len(bad)} of {len(W)} '
          f'cipher words; without the last corrections (sign_values.tsv) {share[True]} of {n} signs ({share[True] / n:.1%})')
    lists.append(f'R{rec}, words that differ (ours: # = no letter): ' + '; '.join(f'{w} / {o}' for w, c, o in bad))
    found += [('R' + rec, a[0] or b[0], a[1], a[2], b[1], b[2]) for a, b in pairs if status(a, b) not in ('agree', 'clear')]
D = tsv(HERE, 'differences.tsv')
assert [tuple(r[:6]) for r in D] == found, 'differences.tsv does not match the comparison'
print(f'differences.tsv: {len(D)} places,', ', '.join(f'{v} {k}' for k, v in collections.Counter(r[6] for r in D).items()) +
      f"; decided on the image: {sum(r[6] != 'open' and 'image' in r[7] for r in D)}")
print('\n' + '\n\n'.join(lists))
