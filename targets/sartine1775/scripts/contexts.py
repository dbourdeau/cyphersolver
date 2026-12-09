"""List each unknown group of a decoded text with its contexts (decoded neighbours). Usage: python3 -I contexts.py key.tsv transcription.txt [W]"""
import sys
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t'); key[g] = '' if v == '0' else v
W = int(sys.argv[3]) if len(sys.argv) > 3 else 5
toks = []
for l in open(sys.argv[2]):
    if l.startswith('#') or not l.strip() or l.startswith('CLEAR'): continue
    parts = l.split('  #')[0].split()
    for g in parts[1:]:
        if '{struck}' in g: continue
        toks.append((parts[0], g.split('{')[0].split('_')[0]))
ctx = {}
for i, (lab, g) in enumerate(toks):
    if g in key: continue
    left = ''.join(key.get(x, '[' + x + ']') for _, x in toks[max(0, i - W):i])
    right = ''.join(key.get(x, '[' + x + ']') for _, x in toks[i + 1:i + 1 + W])
    ctx.setdefault(g, []).append(f'{lab}: {left} <{g}> {right}')
for g in sorted(ctx, key=lambda x: -len(ctx[x])):
    print(f'== {g} ({len(ctx[g])})'); [print('   ' + c) for c in ctx[g]]
