# Exploration only (L3 and L5; never L4's slip). Tentative rule: letters A-N paired by reversal; X<->Z; 24..37 = A..N;
# single digits and 0-digits from the L3 crib.
import sys; sys.path.insert(0,'scripts')
from signs import load, signs
pair={}
AN='ABCDEFGHIJKLMN'
for i,c in enumerate(AN): pair[c]=AN[13-i]
pair['X']='Z'; pair['Z']='X'
for i,c in enumerate(AN): pair[str(24+i)]=c
num={'02':'O','8':'O','2':'U','08':'U','07':'T','3':'T','7':'P','03':'P','5':'R','05':'R','06':'S','4':'S','12':'Y'}
pair.update(num)
for r in load('settle/groups_settled.tsv'):
    if r[0][:2] not in ('L3','L5') or 'red' in r[5]: continue
    s=signs(r[4]); print(r[0], r[3][-25:].rjust(25), ''.join(pair.get(x,'<'+x+'>') for x in s))
