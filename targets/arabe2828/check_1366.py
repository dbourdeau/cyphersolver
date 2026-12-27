"""Compare Arabe 2828 with the copy of 1366 (copy_1366.tsv) and test the dots; writes counts_1366.txt.

Rule tested: a dot count gives the decade of the letter's abjad value (none = units, one = tens, two = hundreds).
Only clear dots are counted ("?" is skipped). The digits are matched to the letters of the reading one by one;
where a digit is missing or wrong, the letter is placed by hand in ALIGN.
"""
import io, os, random
H = os.path.dirname(os.path.abspath(__file__))
VAL = dict(zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ', [*range(1, 10), *range(10, 100, 10), *range(100, 1000, 100), 1000]))
VAL['ى'] = 10
dig = lambda c: str(VAL[c])[0]
dec = lambda c: len(str(VAL[c])) - 1
# (row, copy): letters actually written, when they are not simply all the letters in order
ALIGN = {(18, 'd'): 'شصا', (26, 'd'): 'لارض', (28, 'c'): 'منا', (28, 'd'): 'منا', (37, 'd'): 'ه',
         (41, 'd'): 'اص', (42, 'c'): 'موخ', (50, 'c'): 'الارجارجوحه', (50, 'd'): 'الارجارجوحه'}
rows = [l.rstrip('\n').split('\t') for l in io.open(os.path.join(H, 'copy_1366.tsv'), encoding='utf-8')
        if l.strip() and not l.startswith(('#', 'ref\t'))]
words = [l.rstrip('\n').split('\t') for l in io.open(os.path.join(H, 'words.tsv'), encoding='utf-8')
         if l.strip() and not l.startswith(('#', 'ref\t'))]
assert len(rows) == len(words) == 50
exact, missing, digits, marks = 0, 0, {}, {'c': [], 'd': []}
import re
for n, (r, w) in enumerate(zip(rows, words), 1):
    assert r[0] == w[0], (n, r[0], w[0])
    bare = re.sub(r'[\[\]ـ]', '', w[3])
    assert bare == r[1], (n, bare, r[1])
    d = [re.sub(r'[.:?]$', '', t) if t != '?' else '?' for t in r[3].split()]
    ours = re.sub(r'[{}]', '', w[1]).split()
    assert d == ours, (n, d, ours)
    if r[2] == '-':
        missing += 1
    elif [re.sub(r'\D', '', t) for t in r[2].split()] == [dig(c) for c in r[1]]:
        exact += 1
    for k, col in (('c', 2), ('d', 3)):
        if r[col] == '-':
            continue
        t = r[col].split()
        let = ALIGN.get((n, k), r[1])
        assert len(t) == len(let), (n, k, t, let)
        for i, (x, c) in enumerate(zip(t, let)):
            m = None if x.endswith('?') else 2 if x.endswith(':') else 1 if x.endswith('.') else 0
            marks[k].append((n, i, x, c, m))
def score(ms, clear):
    return sum(m == dec(c) for (_, _, _, c, _), m in zip(ms, clear) if m)
out = ['Arabe 2828 against the copy of 1366 (Chester Beatty Ar 5655), from copy_1366.tsv',
       f'words compared: {50 - missing} ({missing} missing there)',
       f'words where the digits of 1366 are the key\'s digits for our reading: {exact}']
rnd = random.Random(1366)
for k, name in (('c', 'copy of 1366'), ('d', 'Arabe 2828')):
    ms = [m for m in marks[k] if m[4] is not None]
    cl = [m[4] for m in ms]
    ok = score(ms, cl); n = sum(1 for m in cl if m)
    sims = []
    for _ in range(10000):
        s = cl[:]; rnd.shuffle(s); sims.append(score(ms, s))
    out.append(f'{name}: {n} digits with clear dots, {ok} agree with the decade of the letter read; '
               f'dots handed out at random 10,000 times: average {sum(sims)/1e4:.1f}, best {max(sims)}')
    out.append('  against: ' + ', '.join(f'word {a} digit {b+1} ({x} for {c})' for a, b, x, c, m in ms if m and m != dec(c)))
a = {(n, c, i): m for n, i, x, c, m in marks['c'] if m}
f82 = [n for n in range(1, 32)]
C = {(n, i): m for n, i, x, c, m in marks['c'] if m and n in f82 and n != 26}
D = {(n, i): m for n, i, x, c, m in marks['d'] if m and n in f82 and n != 26}
C.update({(26, i): m for n, i, x, c, m in marks['c'] if m and n == 26}); D.update({(26, i + 1): m for n, i, x, c, m in marks['d'] if m and n == 26})
out.append(f'swing passage (f. 82v): {len(C)} dotted digits in 1366, {len(D)} in 2828; the same digit with the same dots in both: {sum(1 for k in C if D.get(k) == C[k])}')
io.open(os.path.join(H, 'counts_1366.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('\n'.join(out))
