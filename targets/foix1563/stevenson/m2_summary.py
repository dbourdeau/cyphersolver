#!/usr/bin/env python3
"""M2 of PROTOCOL.md: which passages does Stevenson's summary render?
Usage: python3 -I m2_summary.py DECODE.txt blind_stems.json 'E1=36 E2=30 ...'"""
import re, sys, json, unicodedata

def norm(s):
    s = re.sub(r'\[[^\]]*\]', '', s).lower()
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))

passages = {m[1]: norm(m[2]) for m in re.finditer(r'^# passage (\w) literal: (.*)$', open(sys.argv[1], encoding='utf-8').read(), re.M)}
stems = json.load(open(sys.argv[2], encoding='utf-8'))
entry = dict(x.split('=') for x in sys.argv[3].split())
table = {}
for e, words in stems.items():
    ws = {norm(w) for w in words}
    ws = {w for w in ws if len(w) >= 5}
    table[entry[e]] = {p: sorted(w for w in ws if w in s) for p, s in passages.items()}
    print(f'entry {entry[e]}: {len(ws)} stems; ' + ', '.join(f'{p} {len(h)}' for p, h in table[entry[e]].items()))
for p in passages:
    others = max(len(v[p]) for k, v in table.items() if k != '47')
    mine = len(table['47'][p])
    print(f'passage {p}: no.47 {mine}, best control {others}, rendered: {mine > others and mine >= 3}  {table["47"][p]}')
