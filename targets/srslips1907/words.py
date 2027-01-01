#!/usr/bin/env python3
"""Word-by-word count of the slips: key output against decryption.txt, under the project's strict rule.

    python targets/srslips1907/words.py            # prints the counts
    python targets/srslips1907/words.py --write    # also writes words.tsv

A cipher word is `read` when decryption.txt gives it without { } and the key gives every letter of it. Values the
key table itself lists as two-way are allowed: capital Р = ф or п, у = ы or ю, ц/ч either way, я written for а,
a comma at the end = ь or punctuation.
Everything else is a hole: `probable` ({x} in decryption.txt), `differs` (a letter supplied, dropped or changed),
`unread` ([?]). Clear text, figures and the clear letter О. (ответ, answer) are not cipher words and are left out.
"""
import csv, pathlib, re, sys, collections, difflib
D = pathlib.Path(__file__).resolve().parent
NULLS = 'γβζω'


def table():
    k = {}
    for r in csv.reader(open(D / 'key.tsv', encoding='utf8'), delimiter='\t'):
        if r[0] in ('cipher',) or r[0].isdigit(): continue
        k[r[0]] = '' if r[1] == '(null)' else r[1]
    return k


K = table()


def options(ch):
    """The plain values the key table allows for one sign, commonest first."""
    if ch in ('N', 'Z'): return ['']
    if ch == 'Р': return ['ф', 'п']
    low = ch.lower()
    if low in 'цч': return [K[low], low]
    if low == 'у': return ['ы', 'ю']
    if low == 'я': return ['а', 'я']
    return [K[low]] if low in K else ['?']


def split(c):
    c = re.sub(r'\(c [^)]*\)', ' ', c)
    return [w for w in re.findall(r"[А-Яа-яіNZγβζω'\[?\],]+(?:-[А-Яа-яіγβζω']+)*", c) if re.search('[А-Яа-яі]', w) or '[?]' in w]


def units(w):
    """[(sign, [values])] of one cipher word. A comma at the end can be punctuation or ь (пароль, images 95 and 106)."""
    w = w.replace('[?]', '').replace('-', ''); body = w.rstrip(',')
    return [(ch, options(ch)) for ch in body] + ([(',', ['', 'ь'])] if body != w else [])


def fits(w, plain):
    """True when the key, with its listed two-way values, gives exactly `plain`."""
    plain = plain.replace('-', ''); st = {0}
    for _, vs in units(w):
        st = {i + len(v) for i in st for v in vs if plain.startswith(v, i)}
    return len(plain) in st


def literal(w): return ''.join(v[0] for _, v in units(w))


def readings():
    """decryption.txt by image: [(word, sure)], in order."""
    out = collections.defaultdict(list); im = None
    for l in open(D / 'decryption.txt', encoding='utf8'):
        m = re.match(r'== image (\d+)', l)
        if m: im = m[1]; continue
        if not im or l.startswith(('EN:', '#')) or not l.strip(): continue
        for m in re.finditer(r'\{([^}]*)\}|\[\?\]|([а-яё]+(?:-[а-яё]+)*)', l.lower()):
            if m[0] == '[?]': out[im].append(('[?]', False))
            elif m[1] is not None: out[im] += [(w, False) for w in re.findall(r'[а-яё]+(?:-[а-яё]+)*', m[1])]
            else: out[im].append((m[2], True))
    return out


def cipher():
    out = collections.defaultdict(list)
    for l in open(D / 'transcription.txt', encoding='utf8'):
        if l[0].isdigit():
            im, c, _ = l.rstrip('\n').split('|'); out[im] += split(c)
    return out


def rows():
    C, R = cipher(), readings()
    for im in C:
        cw, rd = C[im], R[im]
        # align by similarity of key output and reading (Needleman-Wunsch)
        sim = lambda a, b: -0.4 if b[0] == '[?]' else 2 * difflib.SequenceMatcher(None, literal(a), b[0]).ratio() - 0.9
        n, m = len(cw), len(rd); S = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            for j in range(m + 1):
                if i == j == 0: continue
                S[i][j] = max([S[i-1][j-1] + sim(cw[i-1], rd[j-1])] * (i > 0 and j > 0) + [S[i-1][j] - .5] * (i > 0) + [S[i][j-1] - .5] * (j > 0))
        i, j, acc = n, m, []
        while i or j:
            if i and j and abs(S[i][j] - S[i-1][j-1] - sim(cw[i-1], rd[j-1])) < 1e-9: i -= 1; j -= 1; acc.append((cw[i], rd[j]))
            elif i and abs(S[i][j] - S[i-1][j] + .5) < 1e-9: i -= 1; acc.append((cw[i], None))
            else: j -= 1; acc.append((None, rd[j]))
        for w, r in reversed(acc):
            if w in ('О', 'О.') : yield im, w, 'о', 'о', 'clear'; continue
            if w is None: yield im, '', '', r[0], 'no cipher'; continue
            lit = literal(w)
            if r is None or r[0] == '[?]' or '[?]' in w: yield im, w, lit, '[?]', 'unread'
            elif not r[1]: yield im, w, lit, r[0], 'probable'
            elif fits(w, r[0]): yield im, w, lit, r[0], 'read'
            else: yield im, w, lit, r[0], 'differs'


if __name__ == '__main__':
    R = list(rows()); c = collections.Counter(r[4] for r in R); n = sum(c[k] for k in ('read', 'probable', 'differs', 'unread'))
    print(dict(c)); print('cipher words %d, read %d (%.1f %%), holes %d' % (n, c['read'], 100 * c['read'] / n, n - c['read']))
    for k in ('differs', 'unread', 'no cipher', 'clear'): print(k + ':', [(r[0], r[1], r[2], r[3]) for r in R if r[4] == k])
    pr = [r for r in R if r[4] == 'probable']; print('probable that the key gives letter for letter:', sum(fits(r[1], r[3]) for r in pr), 'of', len(pr))
    if '--write' in sys.argv:
        with open(D / 'words.tsv', 'w', encoding='utf8', newline='\n') as f:
            f.write('image\tcipher\tkey output\treading\tstate\n' + ''.join('\t'.join(r) + '\n' for r in R))
