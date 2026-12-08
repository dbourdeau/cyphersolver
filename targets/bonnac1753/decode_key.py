#!/usr/bin/env python3
# usage: python3 decode_key.py key.tsv transcription_X.txt
# Unedited decoding of a transcription with the key: "sure" values only; null codes = ø; any other group = [n] (no sure value).
# Same rule as the frozen validation/src/validation/decode_brut.py; reads key.tsv (status sure / null) or the frozen French table (sûr / nul).
# Lines beginning with # or == are skipped; words in clear « ... » and struck-out groups ~n~ are left out. Last line: groups, groups with a sure value, coverage.
import sys, re
T = {}; N = set()
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) > 2 and p[0].isdigit():
        if p[2] in ('sure', 'sûr'): T[p[0]] = p[1]
        elif p[2] in ('null', 'nul'): N.add(p[0])
tot = ok = 0; out = []
for l in open(sys.argv[2], encoding='utf-8'):
    if not l.strip() or l.startswith('#') or l.startswith('=='): continue
    r = []
    for t in re.sub(r'«[^»]*»', '', l).split():
        if t.startswith('~'): continue
        t = t.strip('^_'); tot += 1
        if t in T: r.append(T[t]); ok += 1
        elif t in N: r.append('ø')
        else: r.append('[' + t + ']')
    out.append(' · '.join(r))
print('\n'.join(out)); print(f"# groups={tot} sure_value={ok} coverage={ok/tot:.4f}")
