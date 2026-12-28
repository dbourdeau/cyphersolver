#!/usr/bin/env python3
"""Decode the messages of this folder with the book and the August key of ../station10ath1920. Writes decryption.txt."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / 'station10ath1920')); import decode as D
out = ['# Written by decode.py. [?] = conjecture; <nnn: a..b> = entry not known, with its alphabetical neighbours; [1234] = damaged group; {r} = repaired, {clear} = taken as a number in clear, see repairs.tsv.', '']
R = H / 'repairs.tsv'
fix = {(r[0], int(r[1])): r[2:4] for r in (l.split('\t') for l in R.read_text(encoding='utf-8').splitlines() if l and l[0] != '#')} if R.exists() else {}
cur = None; tot = {}
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('['): cur = l[1:l.index(']')]; tot[cur] = {}; n = 0; out += ['## ' + l]; continue
    if not l or l[0] == '#': continue
    r = []
    for g in l.split():
        n += 1; f = fix.get((cur, n))
        if f: assert f[0] == g, (cur, n, g, f)
        r.append((g.lstrip('0') + '{clear}', 'number in clear') if f and f[1] == 'clear' else D.show(g, 'aug-1920', f and f[1]))
    out += [l, '   ' + ' | '.join(t for t, _ in r)]
    for _, c in r: tot[cur][c] = tot[cur].get(c, 0) + 1
out.append('')
for k, d in tot.items():
    n = sum(d.values()); s = f"{k}: {n} groups, {d.get('firm', 0)} read ({100*d.get('firm', 0)/n:.0f}%), " + ', '.join(f'{v} {c}' for c, v in d.items() if c != 'firm'); out.append(s); print(s)
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
