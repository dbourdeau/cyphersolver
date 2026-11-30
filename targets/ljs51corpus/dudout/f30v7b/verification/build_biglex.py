#!/usr/bin/env python3
"""build_biglex.py <out.tsv> <min_freq> <files...> — attestation lexicon: 28-letter skeleton forms (same normalisation as
prep.py), 2-12 letters, frequency >= min_freq over all the given OpenITI texts (none is LJS 51 or derived from it)."""
import sys, re, collections
L28 = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
S = set(L28)
MAP = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ة': 'ه', 'ى': 'ي', 'ؤ': 'و', 'ئ': 'ي'}
tr = str.maketrans(MAP)
c = collections.Counter()
for f in sys.argv[3:]:
    for line in open(f, encoding='utf-8', errors='replace'):
        for tok in re.findall(r'[ء-يٰٱ]+', line):
            w = ''.join(ch for ch in tok.translate(tr) if ch in S)
            if 2 <= len(w) <= 12:
                c[w] += 1
mf = int(sys.argv[2])
with open(sys.argv[1], 'w', encoding='utf-8') as o:
    for w, n in sorted(c.items(), key=lambda x: -x[1]):
        if n >= mf:
            o.write(f'{w}\t{n}\n')
# index form for solver.c (one form per line, letter indices 0..27), same order
with open(sys.argv[1].rsplit('.', 1)[0] + '.idx.txt', 'w') as o:
    for w, n in sorted(c.items(), key=lambda x: -x[1]):
        if n >= mf:
            o.write(' '.join(str(L28.index(ch)) for ch in w) + '\n')
