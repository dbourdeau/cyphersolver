#!/usr/bin/env python3
"""Count probable_words.tsv and check it word for word, in order, against the {probable} words of before_2026-12-25/reading_it.md
(the reading as it stood before the main files were updated on 2026-12-25).
Rule for "sure": every sign of the word legible, spelled letter for letter, and every value George Lasry's own or, if set by grid or
context, at rank 1 in value_test.tsv. The last clause was added after the test; it took back Ippolito and Busbacca."""
import os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: open(os.path.join(H, f), encoding='utf8').read()
R = [l.split('\t') for l in rd('probable_words.tsv').splitlines()[1:]]
A = []
for p in re.split(r'^# ', rd('before_2026-12-25/reading_it.md'), flags=re.M)[1:]:
    A += [(p.split()[0], w) for w in re.findall(r'\{([^}]*)\}', re.sub(r'\([^)]*\)', ' ', p))]
assert [(r[0], r[1]) for r in R] == A, [x for x in zip([(r[0], r[1]) for r in R], A) if x[0] != x[1]][:3]
S = collections.Counter(r[4] for r in R); I = collections.Counter(r[3] for r in R)
print(len(R), 'probable words, same list as reading_it.md;', dict(sorted(S.items())))
print('what the image shows:', dict(sorted(I.items())))
T = [l.split('\t') for l in rd('sure_words_touched.tsv').splitlines()[1:]]; d = sum(t[3][0] == '{' for t in T)
print(f"strict count if taken over: 874 + {S['sure']} - {d} = {874+S['sure']-d} of 956 = {(874+S['sure']-d)/956:.4f}")
