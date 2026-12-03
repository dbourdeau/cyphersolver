"""Delastelle 1893 (Cryptographie nouvelle): trifid with two key rounds.

Usage, from the repository root:
    python targets/delastelle1893/scripts/delastelle.py freeze      # check frozen/MANIFEST.sha256
    python targets/delastelle1893/scripts/delastelle.py exercises   # decode the book's exercises 1, 2, 6, 7, 8
    python targets/delastelle1893/scripts/delastelle.py recover     # key from the sentence-1 crib (alphabet-free)
    python targets/delastelle1893/scripts/delastelle.py decode      # decode both sentences with key.tsv

The cipher texts are read from frozen/transcription.txt; the script refuses to run if the manifest does not match.
"""
import hashlib, itertools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.dirname(HERE)
FROZEN = os.path.join(TARGET, 'frozen')
ORDER = '+ABCDEFGHIJKLMNOPQRSTUVXYZW'          # Delastelle's order for decimation (p. 38): + first, W last
NUMS = [a + b + c for a in '123' for b in '123' for c in '123']
A28 = dict(x.split('=') for x in (
    '+=321 A=213 B=232 C=122 D=211 E=312 F=331 G=112 H=313 I=132 J=333 K=111 L=311 M=131 '
    'N=223 O=123 P=113 Q=212 R=322 S=233 T=133 U=231 V=121 X=332 Y=323 Z=221 W=222').split())


def check_manifest():
    for line in open(os.path.join(FROZEN, 'MANIFEST.sha256'), encoding='utf-8'):
        h, f = line.split()
        if hashlib.sha256(open(os.path.join(FROZEN, f), 'rb').read()).hexdigest() != h:
            sys.exit('MANIFEST mismatch: frozen/%s was changed, stop' % f)


def load():
    check_manifest()
    d, cur = {}, None
    for line in open(os.path.join(FROZEN, 'transcription.txt'), encoding='utf-8'):
        line = line.strip()
        m = re.match(r'\[(\w+)\]', line)
        if m:
            cur = m.group(1); d[cur] = ''; continue
        if cur and line and not line.startswith('#'):
            d[cur] += line.replace(' ', '')
    return d


def load_key():
    A, G = {}, {}
    for line in open(os.path.join(TARGET, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        k, v = line.rstrip('\n').split('\t')[:2]
        if k.startswith('round'): G[k] = [int(x) for x in v.split(',')]
        elif k != 'sign': A[k] = v
    return A, G['round1'], G['round2']


def decimate(seq, D, start):
    s = list(seq); i = s.index(start); out = []
    while s:
        i = (i + D - 1) % len(s); out.append(s.pop(i))
    return out


def alpha_letters(D, start):            # letters taken out in turn receive 111, 112, 113, 121 ...
    return dict(zip(decimate(ORDER, D, start), NUMS))


def alpha_numbers(D, start):            # numbers taken out in turn go to + A B C ... (our reading of p. 40)
    return dict(zip(ORDER, decimate(NUMS, D, start)))


def groups(n, G):
    i = k = 0
    while i < n:
        g = G[k % len(G)]; yield i, min(n, i + g); i += g; k += 1


def dec(c, A, G):
    inv = {v: k for k, v in A.items()}; out = []
    for a, b in groups(len(c), G):
        d = ''.join(A[x] for x in c[a:b]); m = b - a
        out += [inv[d[j] + d[m + j] + d[2 * m + j]] for j in range(m)]
    return ''.join(out)


def enc(p, A, G):
    inv = {v: k for k, v in A.items()}; out = []
    for a, b in groups(len(p), G):
        cols = [A[x] for x in p[a:b]]
        d = ''.join(c[0] for c in cols) + ''.join(c[1] for c in cols) + ''.join(c[2] for c in cols)
        out += [inv[d[3 * j:3 * j + 3]] for j in range(b - a)]
    return ''.join(out)


# --- key recovery without any assumption on the alphabet -------------------------------------------------
# Each trifid round only moves digits. Two rounds with groupings G1, G2 are a fixed permutation of the digit
# stream, whatever the alphabet. With the crib, digit k of the cipher equals digit pi(k) of the plaintext: an
# equality between two unknowns (letter, position). Union-find merges them; a grouping pair is impossible when
# two different letters are forced onto the same three classes (same code).

def round_map(n, G):
    f = [0] * (3 * n)
    for a, b in groups(n, G):
        m = b - a
        for j in range(m):
            for t in range(3):
                q = 3 * j + t; f[3 * (a + j) + t] = 3 * (a + q % m) + q // m
    return f


def find(p, x):
    while p[x] != x:
        p[x] = p[p[x]]; x = p[x]
    return x


def constraints(P, C, G1, G2):
    n = len(P); f1, f2 = round_map(n, G1), round_map(n, G2)
    idx = {ch: i for i, ch in enumerate(ORDER)}; par = list(range(81))
    for k in range(3 * n):
        s = f1[f2[k]]
        a = find(par, 3 * idx[C[k // 3]] + k % 3); b = find(par, 3 * idx[P[s // 3]] + s % 3)
        if a != b: par[a] = b
    codes = {}
    for ch in sorted(set(P) | set(C)):
        codes.setdefault(tuple(find(par, 3 * idx[ch] + t) for t in range(3)), []).append(ch)
    collisions = sum(len(v) - 1 for v in codes.values())
    return collisions, par


def cmd_recover():
    T = load(); P, C = T['DEFI_P1'], T['DEFI_S1']
    GS = [[g] for g in range(1, len(P) + 1)] + [[a, b] for a in range(1, 21) for b in range(1, 21) if a != b]
    hits = []
    for G2 in GS:
        for G1 in GS:
            col, par = constraints(P, C, G1, G2)
            if col == 0: hits.append((G1, G2, par))
    print('grouping pairs tested: %d; pairs with no code collision: %d' % (len(GS) ** 2, len(hits)))
    for G1, G2, par in hits:
        roots = sorted({find(par, i) for i in range(81)})
        print('round 1 grouping %s, round 2 grouping %s: %d digit classes' % (G1, G2, len(roots)))
        if len(roots) == 3:
            lab = dict(zip(roots, '123'))
            idx = {ch: i for i, ch in enumerate(ORDER)}
            A = {ch: ''.join(lab[find(par, 3 * idx[ch] + t)] for t in range(3)) for ch in ORDER}
            print('  alphabet (digits up to renaming):', ' '.join('%s=%s' % (k, A[k]) for k in ORDER))
            print('  re-encipher sentence 1 with it:', 'exact' if enc(enc(P, A, G1), A, G2) == C else 'MISMATCH')


def cmd_decode():
    T = load(); A, G1, G2 = load_key()
    for name in ('DEFI_S1', 'DEFI_S2'):
        print(name, dec(dec(T[name], A, G2), A, G1))


def cmd_exercises():
    T = load()
    print('EX1', dec(T['EX1'], alpha_letters(7, '+'), [5, 4, 7]))
    print('EX2', dec(T['EX2'], A28, [8]))
    A = alpha_letters(4, 'P')
    print('EX6', dec(dec(T['EX6'], A, [4]), A, [2, 5]))
    print('EX7', dec(dec(T['EX7'], A, [4]), A, [2, 5]))
    A = alpha_numbers(4, '121')
    print('EX8', dec(dec(T['EX8'], A, [10]), A, [8]), '(only the opening reads: open)')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'decode'
    {'freeze': lambda: (check_manifest(), print('frozen/MANIFEST.sha256: all files match')),
     'recover': cmd_recover, 'decode': cmd_decode, 'exercises': cmd_exercises}[cmd]()
