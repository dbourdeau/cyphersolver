"""collate.py ALIGN.tsv K1_AB.tsv K3.tsv OUT_K4.tsv: counts of the 7142 / item 10 alignment, K1 agreement, and K4.
Variant pairs counted as identical (fixed in the pre-registration): 烟/煙, 于/於."""
import sys, csv, collections
VAR = {'烟': '煙', '于': '於'}
nv = lambda c: VAR.get(c, c)
def key(path):
    k = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f = l.rstrip('\n').split('\t')
        if len(f) > 1: k.setdefault(f[1], set()).add(f[0])
    return k
K1 = key(sys.argv[2]); K3 = key(sys.argv[3])
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf8'), delimiter='\t'))
match = [r for r in rows if r['ci'] != '' and r['gi'] != '']
clear_only = [r for r in rows if r['gi'] == '']; ciph_only = [r for r in rows if r['ci'] == '']
print(f'match columns {len(match)}; characters facing a gap {len(clear_only)}; groups facing a gap {len(ciph_only)}')
k1 = [r for r in match if r['reading'] in K1]
same = [r for r in k1 if any(nv(c) == nv(r['char']) for c in K1[r['reading']])]
print(f'K1-decoded groups in match columns {len(k1)}; giving the aligned character {len(same)}')
for r in k1:
    if r not in same: print('   K1 differs:', r['reading'], '/'.join(K1[r['reading']]), 'vs item 10', r['char'], 'gi', r['gi'])
k1_gap = [r for r in ciph_only if r['reading'] in K1]
print(f'K1-decoded groups facing a gap {len(k1_gap)}:', ' '.join(r['reading'] + '=' + '/'.join(K1[r['reading']]) for r in k1_gap))
cand = collections.defaultdict(set)
for r in match:
    g = r['reading']
    if '?' in g or g in K1 or g in K3 or r['char'] in ('[', ']', '?'): continue
    cand[g].add(r['char'])
K4 = {g: next(iter(c)) for g, c in cand.items() if len(c) == 1}
drop = {g: c for g, c in cand.items() if len(c) > 1}
with open(sys.argv[4], 'w', encoding='utf8') as f:
    f.write('# K4: codes of 7142 aligned with the settled item-10 text, not in K1 (A/B) or K3; one character each\nchar\tcode\n')
    for g in sorted(K4): f.write(f'{K4[g]}\t{g}\n')
print(f'K4 entries {len(K4)}; dropped (two characters) {len(drop)}: {dict((g, "/".join(c)) for g, c in drop.items())}')
