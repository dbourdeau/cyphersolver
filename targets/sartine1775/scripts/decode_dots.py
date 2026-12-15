"""Decode lines with a key, groups separated by dots, unknown as [g]. Usage: python3 -I decode_dots.py key.tsv transcription.txt"""
import sys
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t')[:2]; key[g] = '' if v == '0' else v
n = k = 0
for l in open(sys.argv[2]):
    if l.startswith('#') or not l.strip() or l.startswith('CLEAR'): continue
    p = l.split('  #')[0].split(); out = []
    for g in p[1:]:
        if '{struck}' in g: continue
        g = g.split('{')[0].split('_')[0]; n += 1
        if g in key: k += 1; out.append(key[g] if key[g] else '·')
        else: out.append('[' + g + ']')
    print(p[0], '.'.join(out))
print(f'# {k}/{n} groups have a value ({k/n:.3f})', file=sys.stderr)
