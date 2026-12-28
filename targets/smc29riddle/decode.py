"""Check that the letters of each hidden word add up to its number (names.tsv)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = dict((x.split('=')[0], int(x.split('=')[1])) for x in open('key.txt', encoding='utf8').read().split('\n')[1].split())
for l in open('names.tsv', encoding='utf8').read().strip().split('\n')[1:]:
    n, w, e = l.split('\t')
    print(n, w, e, 'ok' if sum(K[c] for c in w) == int(n) else 'WRONG')
