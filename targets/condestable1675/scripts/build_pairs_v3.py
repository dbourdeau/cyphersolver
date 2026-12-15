"""Key v3 alignment input = key_build/pairs_v2.json + the v2 held-out letter (verification/holdout_v2.txt, its
breaks dropped, against verification/reference_v2.txt). For condestable1675 the reference is cut after
"no puedo conformarme", where the held-out cipher ends (the rest of the translation renders the postscript,
f. 119r, which is not in holdout_v2.txt). Run from the target folder: python3 -I scripts/build_pairs_v3.py OUTDIR"""
import json, os, sys
T = os.path.basename(os.getcwd())
v2 = json.load(open('key_build/pairs_v2.json'))
toks = [x for x in open('verification/holdout_v2.txt').read().split() if x not in ('|', '?')]
ref = open('verification/reference_v2.txt').read().strip()
if T == 'condestable1675':
    end = 'nopuedoconformarme'; ref = ref[:ref.index(end) + len(end)]
v3 = v2 + [{'tokens': toks, 'plain': ref}]
os.makedirs(sys.argv[1], exist_ok=True); json.dump(v3, open(os.path.join(sys.argv[1], 'pairs_v3.json'), 'w'))
print('pairs', [(len(x['tokens']), len(x['plain'])) for x in v3])
