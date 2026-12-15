"""Show every occurrence of given groups in settled transcriptions, decoded with a key (value in <>). 
Usage: python3 -I kwic.py key.tsv W g1,g2,... file1 [file2 ...]"""
import sys
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t')[:2]; key[g] = '' if v == '0' else v
W = int(sys.argv[2]); want = sys.argv[3].split(',')
for f in sys.argv[4:]:
    toks = []
    for l in open(f):
        if l.startswith('#') or not l.strip() or l.startswith('CLEAR'): continue
        parts = l.split('  #')[0].split()
        for g in parts[1:]:
            if '{struck}' in g: continue
            toks.append((parts[0], g.split('{')[0].split('_')[0]))
    tag = f.split('/')[-1][:13]
    for i, (lab, g) in enumerate(toks):
        if g in want:
            L = '.'.join(key.get(x, '[' + x + ']') for _, x in toks[max(0, i - W):i])
            R = '.'.join(key.get(x, '[' + x + ']') for _, x in toks[i + 1:i + 1 + W])
            print(f'{g:>4} {tag} {lab:9} {L} <{g}={key.get(g,"?")}> {R}')
