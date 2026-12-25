"""Constable key v5 alignment input (PROTOCOL_C7.md): key v4 pairs (v5/pairs_v4.json) + the 10 Apr 1675 letter (the C5/C6
held-out, v5/holdout_v5.txt against v5/reference_v5.txt without its heading 'excelentisimosenor'), with the naming rule
NAMING_RULE_jf.md (token j -> f) applied to every pair. Usage: python3 -I build_pairs_c5.py OUT.json"""
import json, sys
P = json.load(open('v5/pairs_v4.json'))
toks = [x for x in open('v5/holdout_v5.txt').read().split() if x not in ('|', '?')]
ref = open('v5/reference_v5.txt').read().strip()
assert ref.startswith('excelentisimosenor'); ref = ref[len('excelentisimosenor'):]
P.append({'tokens': toks, 'plain': ref, 'src': 'C0410 Mss/2414 ff. 183r-184r / ff. 181r-v'})
n = 0
for p in P:
    for i, t in enumerate(p['tokens']):
        if t == 'j': p['tokens'][i] = 'f'; n += 1
json.dump(P, open(sys.argv[1], 'w'))
print('j->f', n, [(len(p['tokens']), len(p['plain'])) for p in P])
