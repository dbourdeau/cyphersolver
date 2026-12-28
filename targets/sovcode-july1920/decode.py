#!/usr/bin/env python3
"""Decode the July 1920 messages with the book and the June key of ../station10ath1920. Writes decryption.txt."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / 'station10ath1920')); import decode as D
out = ['# Written by decode.py. [?] = conjecture; <nnn: a..b> = entry not known, with its alphabetical neighbours; [1234] = damaged group.', '']
cur = None; tot = {}
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('['): cur = l[1:l.index(']')]; tot[cur] = {}; out += ['## ' + l]; continue
    if not l or l[0] == '#': continue
    r = [D.show(g, 'jun-1920') for g in l.split()]; out += [l, '   ' + ' | '.join(t for t, _ in r)]
    for _, c in r: tot[cur][c] = tot[cur].get(c, 0) + 1
out.append('')
for k, d in tot.items():
    n = sum(d.values()); s = f"{k}: {n} groups, {d.get('firm', 0)} read ({100*d.get('firm', 0)/n:.0f}%), " + ', '.join(f'{v} {c}' for c, v in d.items() if c != 'firm'); out.append(s); print(s)
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
