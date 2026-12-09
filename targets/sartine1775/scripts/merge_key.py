import sys
d = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t')[:2]; d[g] = v
for l in open(sys.argv[2]):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.rstrip('\n').split('\t')[:2]; d[g] = v
open(sys.argv[3], 'w').write('# working key = ' + sys.argv[1] + ' + ' + sys.argv[2] + '\n' + ''.join(f'{g}\t{d[g]}\n' for g in sorted(d, key=int)))
