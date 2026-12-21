"""Decode 7274 with key7274.tsv; report per-group status and shares. Usage: python -I tools/decode.py <dir>"""
import sys, os, csv
d = sys.argv[1]
key = {}
for row in csv.DictReader(open(os.path.join(d, 'key7274.tsv'), encoding='utf-8'), delimiter='\t'):
    key[row['group']] = (row['value'], row['status'])
alias = {'b/6': 'b'}
tot = {}; out = []
for line in open(os.path.join(d, 'transcription.txt'), encoding='utf-8'):
    if not line.startswith('P'): continue
    pid, scan, rest = line.rstrip('\n').split('\t')
    before, groups, after = [s.strip() for s in rest.split('|')]
    gs = groups.split()
    dec = []
    for g in gs:
        v, s = key.get(alias.get(g, g), ('?', 'U'))
        s = s.rstrip('?') if s != 'D?' else 'D'
        tot[s] = tot.get(s, 0) + 1
        dec.append((g, v, s))
    out.append((pid, before, dec, after))
for pid, before, dec, after in out:
    print(pid, '|', before, '|', ' '.join(f'{g}={v}[{s}]' for g, v, s in dec), '|', after)
n = sum(tot.values())
print('groups', n, tot)
for s in sorted(tot): print(f'  {s}: {tot[s]} ({tot[s]/n:.3f})')
