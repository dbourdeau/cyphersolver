"""Constable key v4 alignment input (verification/PROTOCOL_C5.md): key_build/pairs_v3.json + the C3 held-out
(holdout_v3.txt against reference_v3.txt) + the C4 held-out (9 May 1674: holdout_v4.txt against reference_v4.txt).
Run from the target folder: python3 -I scripts/build_pairs_v4.py OUT.json"""
import json, sys
P = json.load(open('key_build/pairs_v3.json'))
for h, r in (('verification/holdout_v3.txt', 'verification/reference_v3.txt'), ('verification/holdout_v4.txt', 'verification/reference_v4.txt')):
    P.append({'tokens': [x for x in open(h).read().split() if x not in ('|', '?')], 'plain': open(r).read().strip()})
json.dump(P, open(sys.argv[1], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in P])
