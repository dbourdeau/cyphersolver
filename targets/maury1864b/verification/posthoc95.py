"""Post-freeze check for item 95 (not the frozen test): how often does a shuffled COMPLETEVICTORY
turn the first two groups (HCDIJ, JHYM) into English number words, as the true key does?
Run from this folder: python3 posthoc95.py > posthoc95_v1.txt"""
import random
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; K = 'COMPLETEVICTORY'
NUM = set('ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN NINETEEN TWENTY THIRTY FORTY FIFTY SIXTY SEVENTY EIGHTY NINETY HUNDRED THOUSAND'.split())
def d(g, key, ph): return ''.join(A[(A.index(c) - A.index(key[(ph + i) % 15])) % 26] for i, c in enumerate(g))
def hits(key): return sum(w in NUM for w in (d('HCDIJ', key, 0), d('JHYM', key, 5)))
print('true key:', d('HCDIJ', K, 0), d('JHYM', K, 5), 'number words:', hits(K))
rng = random.Random(20261209)
n = [hits(''.join(rng.sample(K, 15))) for _ in range(100000)]
print('100000 shuffled keys: one number word %d, both %d' % (sum(x >= 1 for x in n), sum(x == 2 for x in n)))
print('group 3 at the strict phase:', d('PWGRI', K, 9), '+ C ->', d('C', K, 14), '+', d('FOZ', K, 15))
print('group 4 EAH: strict phase 3 ->', d('EAH', K, 3), '; one key letter skipped (phase 4) ->', d('EAH', K, 4))
print('the skipped key letter is', K[3], '; D under it would be cipher', A[(A.index('D') + A.index(K[3])) % 26])
