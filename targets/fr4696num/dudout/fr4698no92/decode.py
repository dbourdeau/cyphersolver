"""Applies key no. 19 to ct.txt group by group; nothing corrected. Usage: python3 -I -B decode.py ct.txt keys/n19.tsv"""
import sys
K = dict(l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8'))
K.update({'1d0': 'Piemonte', '2a3': 'nulle'})      # figure-letter-figure codes of the same sheet
n = 0
for l in open(sys.argv[1], encoding='utf-8'):
    if l[0] == '#': continue
    ref, *g = l.split()
    n += sum(x != '|' for x in g)
    print(ref, ' '.join('|' if x == '|' else '-' if K[x] == 'nulle' else K[x] if len(K[x]) == 1 else f'[{K[x]}]' for x in g))
print('# groups:', n)
