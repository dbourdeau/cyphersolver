"""The one count of this folder, and its parts.

Cipher word = a word between the double brackets of reading.md.
Exact = no single square bracket in the word: every letter comes from the number as written, with the key file as it stands.
Without a doubtful number = exact, and no number of the word carries a "?" in transcription.txt. To find the numbers of a
word, the letters that decode.py gives are laid beside the letters of reading.md; the program stops if an exact word is not
there letter by letter.

    python verification/count.py"""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H))
import decode as D
CONTRA = set()


def plain(x):
    x = x.lower().replace('ñ', '\1')
    return ''.join(c for c in unicodedata.normalize('NFD', x) if c.isalpha() or c in '[]\1').replace('\1', 'ñ')


def readings():
    R = {}
    for b in re.split(r'^## ', (H / 'reading.md').read_text(encoding='utf8'), flags=re.M)[1:]:
        R[b.split()[0]] = [x for p in re.findall('⟦([^⟧]*)⟧', b) for x in p.split()]
    return R


def count(i, words, t, s, body, val):
    """-> cipher words, exact, exact without a doubtful number"""
    nums = [g for r in D.runs(body) for g in r]
    d = [(c, k) for k, g in enumerate(nums) for c in (val(t, s, g) or '_')]
    P = []                                          # letter, bracketed, word, inside an exact word
    for w, x in enumerate(words):
        on = False
        for n, c in enumerate(plain(x)):
            if c in '[]': on = c == '['
            else: P.append((c, on, w, '[' not in x and n > 0))
    same = lambda a, b: a == b or t == 'M17' and {a, b} == {'u', 'v'}
    N, M = len(d), len(P)
    C = [[0.0] * (M + 1) for _ in range(N + 1)]; B = [[''] * (M + 1) for _ in range(N + 1)]
    for n in range(N + 1):
        for m in range(M + 1):
            if n == m == 0: continue
            o = []
            if n and m: o.append((C[n - 1][m - 1] + (0.5 if P[m - 1][1] else 0 if same(d[n - 1][0], P[m - 1][0]) else 60), 'b'))
            if m: o.append((C[n][m - 1] + (1 if P[m - 1][1] else 60), 'p'))
            if n: o.append((C[n - 1][m] + (60 if m < M and P[m][3] else 1.1), 'd'))
            C[n][m], B[n][m] = min(o)
    n, m, hit = N, M, {}
    while n or m:
        b = B[n][m]
        if b == 'b': hit[m - 1] = n - 1
        n -= b != 'p'; m -= b != 'd'
    exact = [w for w, x in enumerate(words) if '[' not in x and (i, plain(x)) not in CONTRA]
    good = 0
    for w in [w for w, x in enumerate(words) if '[' not in x]:
        L = [hit.get(m) for m, p in enumerate(P) if p[2] == w]
        assert None not in L and L == list(range(L[0], L[0] + len(L))) and all(same(d[a][0], p[0]) for a, p in zip(L, [p for p in P if p[2] == w])), (i, words[w])
        good += w in exact and not any(nums[d[a][1]].endswith('?') for a in L)
    return len(words), len(exact), good


def all_counts():
    R = readings(); val = D.value
    if hasattr(D, 'tables'): T = D.tables(); val = lambda t, s, g: D.value(T, t, s, g)
    return {i: count(i, R[i], t, s, body, val) for i, key, t, s, body in D.telegrams()}


if __name__ == '__main__':
    T = {r['id']: r for r in csv.DictReader(open(H / 'telegrams.tsv', encoding='utf8'), delimiter='\t')}
    for i, c in all_counts().items():
        assert c == tuple(int(T[i][k]) for k in ('cipher_words', 'exact', 'exact_without_doubtful_number')), (i, c)
    HELD = ('f6208_im176 f6208_im180 f8780_im260 f8780_im278 f8780_im297 f9354_im266 f9354_im278 f9361_im691 '
            'f9361_im707 f9361_im720 f9361_im731').split()
    NEW = ('f8780_im035 f8780_im046 f7625_im055 f7625_im052 f7625_im863 f0170_im398 '
            'f0170_im030 f6208_im200').split()
    PARTS = [
        ('all', lambda r: True),
        ('drawn by lot; table 2 stamped before their images were saved', lambda r: r['id'] in HELD),
        ('found later; table 2 stamped before their images were saved', lambda r: r['id'] in NEW)]
    for name, f in PARTS:
        L = [r for r in T.values() if f(r)]
        w, e, d = (sum(int(r[k]) for r in L) for k in ('cipher_words', 'exact', 'exact_without_doubtful_number'))
        print(f'{name}: {len(L)} telegrams, {sum(int(r["numbers"]) for r in L)} numbers, {w} cipher words, exact {e} = {100 * e / w:.1f}%, without a doubtful number {d} = {100 * d / w:.1f}%')
    for c in ('read', 'read in part', 'decoded, not read'):
        L = [i for i, r in T.items() if r['class'] == c]
        if L: print(f'{c}: {len(L)}' + ('' if len(L) > 9 else ' (' + ', '.join(L) + ')'))
