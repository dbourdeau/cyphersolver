#!/usr/bin/env python3
"""Second measure, added AFTER control.py had given 1/4: the lexicon is folded to the spelling of the line
(no diacritics, j written i). Same key, same 5000 random pairings. Not part of PREREG.md."""
import pathlib, random, sys, collections
here = pathlib.Path(__file__).resolve().parent
lex = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / 'forbes1760' / 'audit_lexicon_pl1760.txt'
fold = str.maketrans('ąćęłńóśźżj', 'acelnoszzi')
words = {w.strip().lower().translate(fold) for w in lex.read_text(encoding='utf-8').split()}
cipher = ' '.join(l for l in (here / 'transcription.txt').read_text().splitlines() if not l.startswith('#')).replace('+', ' ').split()
A = 'abcdefghiklmnopqrstuwxyz'
key = dict(zip(A, 'badcfehgkimlonqpsrutxwzy'))
dec = lambda k, w: ''.join(k[c] for c in w)
for c in cipher: print(c, '->', dec(key, c), 'in folded lexicon' if dec(key, c) in words else 'absent')
rng, dist = random.Random(1734), collections.Counter()
for _ in range(5000):
    l = list(A); rng.shuffle(l); k = {}
    for a, b in zip(l[::2], l[1::2]): k[a] = b; k[b] = a
    dist[sum(dec(k, w) in words for w in cipher)] += 1
print('true key', sum(dec(key, w) in words for w in cipher), '; random pairings (score: count)', dict(sorted(dist.items())))
