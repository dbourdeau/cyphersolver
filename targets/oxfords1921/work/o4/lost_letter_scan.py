"""Where is the letter lost in the four-letter group BWNG? Every letter at each of the five places, decrypted with the
PAKSTER square (key_O4.txt): print the cases that give the word ENGLAND."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bt
from w2_decode import square, dec
sq = square('PAKSTER'); n = 0
for i in range(5):
    for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        v = bt.CT + 'BWNG'[:i] + c + 'BWNG'[i:] + 'UREND'; n += 1
        d = ''.join(dec(sq, v if len(v) % 2 == 0 else v + 'X'))
        if 'ENGLAND' in d: print('place', i + 1, 'letter', c, d[-14:])
print(n, 'cases tried')
