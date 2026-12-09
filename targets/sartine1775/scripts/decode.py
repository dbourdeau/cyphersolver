"""Decode a settled transcription with a key. Unknown groups shown as [g]; nulls dropped.
Usage: python3 -I decode.py key.tsv transcription.txt [--lines]"""
import sys
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t'); key[g] = '' if v == '0' else v
out = []; unk = {}; n = k = 0
for l in open(sys.argv[2]):
    if l.startswith('#') or not l.strip() or l.startswith('CLEAR'): continue
    parts = l.split('  #')[0].split(); lab = parts[0]; s = []
    for g in parts[1:]:
        b = g.split('{')[0].split('_')[0]
        if '{struck}' in g: continue
        n += 1
        if b in key: s.append(key[b]); k += 1
        else: s.append('[' + b + ']'); unk[b] = unk.get(b, 0) + 1
    out.append((lab, ''.join(s)))
if '--lines' in sys.argv:
    for lab, s in out: print(lab, s)
else:
    print(''.join(s for _, s in out))
print(f'# tokens {n}, known {k} ({k/n:.3f}), distinct unknown {len(unk)}', file=sys.stderr)
print('# unknown by frequency: ' + ' '.join(f'{g}:{c}' for g, c in sorted(unk.items(), key=lambda x: -x[1])[:80]), file=sys.stderr)
