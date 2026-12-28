"""Tests run on the two Herald notices: every shift and reversed-alphabet shift, forwards and backwards. Prints them all; read by eye."""
import sys
for text in sys.argv[1:] or ['jhdf ivb vbo uhbvrgga', 'ukwdka lqmgnkod', 'ukwdka lqmgakod']:
    print('==', text)
    for rev in (0, 1):
        for k in range(26):
            print(rev, k, ''.join(chr(((25 - (ord(c) - 97) if rev else ord(c) - 97) + k) % 26 + 97) if c.isalpha() else c for c in text))
