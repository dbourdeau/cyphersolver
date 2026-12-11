#!/usr/bin/env python3
"""Decode once, with the key sheet unchanged, the seven target groups of No. 55 (0104L line 8, from 229),
as read by A, B and reader C, plus the clerk's figures. python3 decode_gap.py ../../../morris1813/beling/key/codebook_M97_13_transcription.csv"""
import csv, sys
key = {int(r['code_number']): r['reading'] for r in csv.DictReader(open(sys.argv[1], encoding='utf8'))}
rows = {
    'A': '229_ 520?/020_ 792 198 1148 257?/254 1497',
    'B': '229_ 520_ 792 198?/190 1148 857?/851 1497',
    'C': '229_ 020?/080 792 198 1148?/1128 857?/837/257 1497',
    'clerk (frame 0102)': '229 520 792 198/178 1148 854 1497',
}
for who, s in rows.items():
    out = []
    for t in s.split():
        alts = [a for a in t.replace('_', '').replace('?', '').split('/')]
        out.append(' or '.join(f'{a}={key.get(int(a), "-") or "-"}' for a in alts))
    print(f'{who}:\n  ' + '\n  '.join(out))
