"""Key v7 alignment input (PROTOCOL_C9.md): key v5 pairs + the C7 passage (27 Mar 1675, holdout_v7.txt against
reference_v7.txt; '|' and '?' dropped, body and postscript joined). Usage: python3 -I build_pairs_v7.py OUT.json"""
import json, sys
P = json.load(open('pairs_v5.json'))
toks = [x for x in open('holdout_v7.txt').read().split() if x not in ('|', '?')]
P.append({'tokens': toks, 'plain': open('reference_v7.txt').read().strip(), 'src': 'C0327 Mss/2414 ff. 135r-136v / ff. 137r-138r'})
json.dump(P, open(sys.argv[1], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in P])
