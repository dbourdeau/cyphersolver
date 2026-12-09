#!/usr/bin/env python3
# usage: python3 decode_key.py key.tsv transcription_X.txt
# Unedited decoding of a transcription with the key. Same rule as the frozen validation/src/validation/decode_v3.py (PREREG-VH-5):
#   only values of status "sure" are applied; a group with no sure value (absent from the key, probable, unknown) is shown as « · »;
#   a group classed null is left out (and is not counted); nothing is corrected afterwards.
# A group is a number with its mark (- bar, " two strokes, + cross, ° ring, or none); a trailing ? (doubtful) is dropped.
# Only lines "Lnn ..." are read; a comment after # on the same line is ignored; lines beginning with # or == are skipped.
# Output: one line per manuscript line (« Lnn » then the values), then "# groups=... sure_value=... coverage=...".
# Reads key.tsv (status sure / null) or the frozen French table (sûr / nul).
import sys, re
T = {}; N = set()
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 3 or l.startswith('#') or p[0] == 'code': continue
    c = p[0].strip(); s = p[2].strip()
    if s in ('sure', 'sûr') and p[1].strip(): T[c] = p[1].strip()
    if s in ('null', 'nul'): N.add(c)
tot = ok = 0; out = []
for l in open(sys.argv[2], encoding='utf-8'):
    m = re.match(r'(L\d+)\s+(.*)', l)
    if not m: continue
    s = []
    for t in m[2].split('#')[0].split():
        if not re.match(r'\d', t): continue
        t = t.rstrip('?'); tot += 1
        if t in T: s.append(T[t]); ok += 1
        elif t in N: tot -= 1
        else: s.append('·')
    out.append(m[1] + ' ' + ' '.join(s))
print('\n'.join(out))
print(f"# groups={tot} sure_value={ok} coverage={ok/max(tot,1):.4f}")
