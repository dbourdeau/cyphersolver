"""Write validation.tsv for docs/_validate.py (added 28 Nov 2026, after the frozen tests): every sign of the
number-letter groups of the three letters, in text order, with the letter key_v1.tsv gives it ('?' for the sign 11,
which the key lacks). The red letter runs of DCXXI.7.657.2 (a shift cipher) are left out. Usage, from this folder:
  python3 -I scripts/make_validation.py scripts settle/groups_settled.tsv key_v1.tsv validation.tsv"""
import sys
sys.path.insert(0, sys.argv[1])
from signs import load, signs
key = {}
for l in open(sys.argv[3], encoding='utf-8'):
    if not l.startswith('#'):
        p = l.rstrip('\n').split('\t'); key[p[0]] = p[1]
out = ['# model: es-modern', '# source: settle/groups_settled.tsv, key_v1.tsv (number-letter groups of L3, L4, L5)',
       '# note: red letter runs of DCXXI.7.657.2 left out (shift cipher, not token-aligned)']
for r in load(sys.argv[2]):
    if 'red' in r[5].lower() and not r[0].startswith('L4.'): continue
    for s in signs(r[4]): out.append(f'{s}\t{key.get(s, "?")}')
open(sys.argv[4], 'wb').write(('\n'.join(out) + '\n').encode('utf-8'))
print(len(out) - 3, 'signs')
