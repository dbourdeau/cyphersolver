"""Build transcription_settled_v2.txt from v1 + the blind tall-sign classes (transcription/tall_signs_B.tsv) + two segmentation
decisions: s.U -> W (the w-sign, two strokes) and s.[n4] / s.I -> H (the u-sign, two strokes). See transcription/SETTLEMENT_v2.md."""
import re, os, csv
from collections import defaultdict
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [r for r in csv.reader(open(os.path.join(B, 'transcription', 'tall_signs_B.tsv')), delimiter='\t') if r and not r[0].startswith(('#', 'line'))]
cls = defaultdict(list)
for r in sorted(rows, key=lambda r: (r[0], int(r[1]), int(r[2]))):
    cls[r[0].replace(' ', '')].append(r[4])
# helper rows that do not correspond to a v1 B token: P3R Rb word 2 sign 1 (v1 {8/S}, helper {B/S} T3)
SKIP = {('P3RRb', 0)}
CODE = {'T3': 'B', 'T2': 'K', 'T1': 'F'}
SPECIAL = {('P1L01', 0): '{K/B}', ('P3LLb', 1): '{B/F}', ('P1L10', 0): '{I/B}'}
out = []
for l in open(os.path.join(B, 'transcription', 'transcription_settled_v1.txt'), encoding='utf-8').read().split('\n'):
    if not l.startswith('P'):
        out.append(l.replace('settled transcription v1', 'settled transcription v2')); continue
    lid, body = l.split(':', 1); key = lid.replace(' ', '')
    seq = [c for i, c in enumerate(cls[key]) if (key, i) not in SKIP]
    k = 0
    def rep(m):
        global k
        tok = m.group(0); idx = k; k += 1
        if (key, idx) in SPECIAL and not (key == 'P1L10'): return SPECIAL[(key, idx)]
        if key == 'P1L10':
            if idx == 0: return '{I/B}'
            c = seq[idx - 1]
        else:
            c = seq[idx]
        if c == 'T?': return '{B/F}'
        return CODE[c]
    body = re.sub(r'\{B/I\}|(?<![A-Za-z\[{/])B(?![/\]])', rep, body)
    if key == 'P3RRb': body = body.replace('{8/S}.', '{B/S}.')
    body = body.replace('s.U', 'W').replace('s.[n4]', 'H').replace('s.I', 'H')
    out.append(lid + ':' + body)
open(os.path.join(B, 'transcription', 'transcription_settled_v2.txt'), 'w', encoding='utf-8').write('\n'.join(out))
