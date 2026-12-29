"""Rank runs of 5+ odd lines (the diplomatic-cipher type): nonsense full of digits and odd signs, not capitals, numerals or minim blur.
usage: python -X utf8 rank_runs.py odd_runs.tsv docs.tsv out.tsv"""
import sys, rank, unicodedata
docs = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf8')}; K = []
for l in open(sys.argv[1], encoding='utf8'):
    r = l.rstrip('\n').split('\t'); t = r[11]; f = rank.feats(t); c = [x for x in t if not x.isspace() and x != '/']
    odd = sum(x.isdigit() or (x.isalpha() and not x.isascii() and len(unicodedata.normalize('NFD', x)) == 1) or x in '+&⁊=*' for x in c) / max(len(c), 1)
    if f[0] < .4 and f[1] < .6 and f[2] < .5 and f[5] >= 12 and float(r[6]) < 2.5:
        d = docs[r[0]]; K.append((float(r[5]) * (odd + .1) * min(int(r[3]), 40) ** .5, d[2], d[3], d[5], r[1], r[2], r[3], r[5], r[6], round(odd, 2), t, r[0], d[9]))
K.sort(key=lambda k: -k[0])
open(sys.argv[3], 'w', encoding='utf8').writelines('%.1f\t' % k[0] + '\t'.join(map(str, k[1:])) + '\n' for k in K); print(len(K), 'runs kept')
