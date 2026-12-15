"""Pair-by-pair decoding of 7103 sheet 2 with sheet v22 AS IT IS (diagnostic; the measure is prereg_7103_sheet2/MESURE-F2.txt).
usage: python3 decode_7103_sheet2.py key_v22_dominguez.tsv prereg_7103_sheet2/T-F2-chiffre.txt
Pairs are taken greedily left to right (row letter + column letter); [x?] = letter left over (no such pair on the sheet)."""
import sys
m = {}
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 2 and not l.startswith('#') and len(p[0]) == 2: m[p[0]] = p[1].lower()
s = [x for x in open(sys.argv[2], encoding='utf-8') if x.startswith('7103f2')][0].rstrip('\n').split('\t')[1]
for n, seg in enumerate(s.split('|'), 1):
    w = ''.join(seg.split()); out = []; i = 0
    while i < len(w):
        p = w[i:i + 2]
        if p in m: out.append(f'{p}={m[p]}'); i += 2
        else: out.append(f'[{w[i]}?]'); i += 1
    print(f'S{n}\t{w}\n\t' + ' '.join(out) + '\n\t=> ' + ''.join(x.split('=')[1] if '=' in x else '?' for x in out))
