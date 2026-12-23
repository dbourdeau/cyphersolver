"""Key v5 alignment input for monterrey1674 (verification/PROTOCOL_v6.md): the key v3 pairs (key_build/pairs_v4.json)
+ the H3 held-out (holdout_v3.txt against reference_v3.txt) + the 16 Sep 1674 letter (holdout_v4.txt against
reference_v4.txt, f. 175r settled). Spanish letters only: nothing from 23 Sep or the 1 Sep memorandum.
Run from the target folder: python3 -I scripts/build_pairs_v6.py OUT.json"""
import json, sys
P = json.load(open('key_build/pairs_v4.json'))
for h, r in (('verification/holdout_v3.txt', 'verification/reference_v3.txt'), ('verification/holdout_v4.txt', 'verification/reference_v4.txt')):
    P.append({'tokens': [x for x in open(h).read().split() if x not in ('|', '?')], 'plain': open(r).read().strip()})
json.dump(P, open(sys.argv[1], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in P])
