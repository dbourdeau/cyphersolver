#!/usr/bin/env python3
"""The two cipher copies of letter 1 against the two clear copies, and against 1000 shuffled keys. Standard library only.
python controls/clear.py > controls/CLEAR.txt   (from the folder letter1)
The reader of the signs knew the key, and the text of the first clear copy was at hand: this is a check of the output, not a blind test. The texts compared are the mechanical output of ../key.tsv, cancelled signs left out,
the first value where a sign has two, nothing corrected.
Score: letters of the clear copy that stand in the same order in the output (longest common subsequence) over all its letters.
Shuffled key: the values of the bases are permuted among the bases, those of the marks among the marks, those of the bare signs among the bare signs."""
import difflib, random, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent.parent
SEED, N = 20270101, 1000
K = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, s, v = l.split('\t')[:3]
    K.setdefault(k, {}).setdefault(s, v)
NUM = {'CCLxxV U': 'dozientos y setenta y cinco mil', 'iiijo': 'quatro', 'iiij': 'quatro', '1554': 'mil y quinientos y cinquenta y quatro', '&c.': 'etc'}


def letters(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha() or c == ' ')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')


def clear(n):
    out, join = [], ''
    for l in (H / f'clear{n}.txt').read_text(encoding='utf-8').splitlines():
        if l[0] == '#' or '{' in l:
            continue
        out.append(re.sub(r'\S*<[^>]*>\S*', ' § ', l.split(None, 1)[1]))      # a word under the stain, whole or in part, is left out
    s = ' '.join(out)
    for a, b in NUM.items():
        s = s.replace(a, b)
    return [x if x == '§' else letters(x) for x in re.sub(r'[\[\]/]', '', s).split() if x == '§' or letters(x)]


def signs(c):
    return [t for l in (H / f'transcription_{c}.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#' for t in l.split()[1:]
            if t != '[?]' and t[-1] != ':' and t[0] != '~']


def decode(toks, bare, base, mark):
    o = []
    for t in toks:
        t = t.lstrip('^')
        o.append(K['word'].get(t) or bare.get(t) or base[t[:-1]] + mark[t[-1]])
    return letters(''.join(o)).replace(' ', '')


def lcs(a, b):
    m, full, v = {}, (1 << len(a)) - 1, (1 << len(a)) - 1
    for i, c in enumerate(a):
        m[c] = m.get(c, 0) | 1 << i
    for c in b:
        u = v & m.get(c, 0)
        v = ((v + u) | (v - u)) & full
    return len(a) - bin(v).count('1')


def shuf(d, r):
    v = list(d.values())
    r.shuffle(v)
    return dict(zip(d, v))


C = {n: clear(n) for n in (1, 2)}
T = {c: signs(c) for c in 'ab'}
print('Written by controls/clear.py. Share of the letters of each clear copy found, in order, in the mechanical output of the key.')
print(f'1000 shuffled keys, seed {SEED}.\n')
print('cipher copy\tclear copy\tkey\tshuffled: best\tmean')
for c in 'ab':
    for n in (1, 2):
        r, w = random.Random(SEED), ''.join(x for x in C[n] if x != '§')
        real = lcs(w, decode(T[c], K['bare'], K['base'], K['mark']))
        S = [lcs(w, decode(T[c], shuf(K['bare'], r), shuf(K['base'], r), shuf(K['mark'], r))) for _ in range(N)]
        print(f'{c.upper()}\t{n}\t{real} of {len(w)} = {real / len(w):.1%}\t{max(S) / len(w):.1%}\t{sum(S) / N / len(w):.1%}')

# the words, one against the other
W = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
same = lambda s: re.sub(r'([^aeiou])\1+', r'\1', re.sub(r'm(?=[bp])', 'n', letters(s).replace('ch', '#').replace('h', '').replace('#', 'ch').replace('z', 'c')))
text = [(r[0], x) for r in W for x in (r[1] or r[6]).split()]
print('\nThe words of the letter (copy A) against each clear copy; spelling aside (u = v, i = j = y, z = ç = c, h silent, doubled consonants).')
for n in (1, 2):
    a, b = [same(x) for _, x in text], [x if x == '§' else same(x) for x in C[n]]
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    eq, known = sum(j - i for o, i, j, k, l in ops if o == 'equal'), sum(x != '§' for x in b)
    print(f'\nclear copy {n}: {eq} of its {known} words that can be read stand in the cipher in the same order. All differences, cipher : clear copy')
    for o, i, j, k, l in ops:
        if o != 'equal' and '§' not in b[k:l] and ''.join(a[i:j]) != ''.join(b[k:l]):
            print(f"  {text[min(i, len(text) - 1)][0]}  {' '.join(x for _, x in text[i:j]) or '-'} : {' '.join(C[n][k:l]) or '-'}")
