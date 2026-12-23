#!/usr/bin/env python3
"""Do the 17 values fixed by T. C. De Leon's translation of No. 13 fit the new words of No. 14? The rule was written first: RULE.txt.

    python targets/deleon1864/control/wrong_key_test.py

letter_pairs.tsv: letter pairs counted in the text of ORN series II vol. 3 (_ = edge of a word). Measure 2 needs /usr/share/dict/words.
"""
import csv, math, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent; D = H.parent
K = {r['sign']: r['letter'] for r in csv.DictReader(open(D / 'key.tsv', encoding='utf-8'), delimiter='\t') if r['letter']}
words = lambda n: re.findall(r'\{([^}]*)\}', (D / 'ct' / n).read_text(encoding='utf-8'))
S = sorted(set(''.join(words('deleon_13.txt')))); new = words('deleon_14.txt')[11:]; assert len(S) == 17 and len(new) == 21
P = {(r['first'], b): int(n) for r in csv.DictReader(open(H / 'letter_pairs.tsv'), delimiter='\t') for b, n in r.items() if b != 'first'}
A = sorted({a for a, _ in P}); T = {a: sum(P[a, b] for b in A) for a in A}; LP = {(a, b): math.log10((P[a, b] + 1) / (T[a] + 27)) for a, b in P}
pairs = [(a, b) for w in new for a, b in zip('_' + w, w + '_') if all(c == '_' or c in S for c in (a, b))]
full = [w for w in new if all(c in S for c in w)]
dic = pathlib.Path('/usr/share/dict/words'); E = {w for w in dic.read_text().split('\n') if w[:1].islower() and len(w) >= 4} if dic.exists() else set()
one = lambda k: sum(LP[k[a], k[b]] for a, b in pairs) / len(pairs)
two = lambda k: sum(len(w) for w in full if len(w) >= 4 and ''.join(k[c] for c in w) in E)
real = {**K, '_': '_'}; r1, r2 = one(real), two(real); random.seed(1864); L = [K[s] for s in S]; a, b = [], []
for _ in range(100000):
    random.shuffle(L); k = {**dict(zip(S, L)), '_': '_'}; a.append(one(k)); b.append(two(k))
print(f'{len(pairs)} letter pairs; {len(full)} of 21 new words use only the 17 signs')
print(f'1 letter pairs: real {r1:.3f}; random mean {sum(a) / len(a):.3f}, best {max(a):.3f}; as good as the real key: {sum(x >= r1 for x in a)} of 100000')
if E: print(f'2 letters in dictionary words of 4 or more: real {r2}; random mean {sum(b) / len(b):.2f}, best {max(b)}; as good: {sum(x >= r2 for x in b)} of 100000')
