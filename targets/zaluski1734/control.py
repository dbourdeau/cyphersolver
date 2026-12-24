#!/usr/bin/env python3
"""Decode the margin line with the rule of the letter; compare with 5000 random reciprocal pairings.
Run from anywhere: python3 control.py [lexicon]  (default: ../forbes1760/audit_lexicon_pl1760.txt)"""
import pathlib, random, sys, collections
here = pathlib.Path(__file__).resolve().parent
lex = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / 'forbes1760' / 'audit_lexicon_pl1760.txt'
words = {w.strip().lower() for w in lex.read_text(encoding='utf-8').split()}
text = lambda f: ' '.join(l for l in (here / f).read_text().splitlines() if not l.startswith('#'))
cipher = text('transcription.txt').replace('+', ' ').split()
A = 'abcdefghiklmnopqrstuwxyz'
key = {l.split('\t')[0]: l.split('\t')[1] for l in (here / 'key.tsv').read_text().splitlines()[1:]}
assert all(key[key[c]] == c for c in A) and ''.join(key[c] for c in A) == 'badcfehgkimlonqpsrutxwzy'
dec = lambda k, w: ''.join(k[c] for c in w)
plain = [dec(key, w) for w in cipher]
print('letters', sum(map(len, cipher)), 'words', len(cipher))
for c, p in zip(cipher, plain): print(c, '->', p, 'in lexicon' if p in words else 'not in lexicon')
rng, dist = random.Random(1734), collections.Counter()
for _ in range(5000):
    l = list(A); rng.shuffle(l); k = {}
    for a, b in zip(l[::2], l[1::2]): k[a] = b; k[b] = a
    dist[sum(dec(k, w) in words for w in cipher)] += 1
print('true key', sum(p in words for p in plain), '; random pairings (score: count)', dict(sorted(dist.items())))
blind = text('blind_copy.txt').replace('.', '').replace('t ', ' ').split()
print('blind copy identical to transcription:', blind == cipher)
