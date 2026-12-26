# Check a hand alignment against its numbers file: every group covered exactly once, in order, numbers matching.
# Usage: python3 -I check_align.py no7-numbers.txt no7-alignment.tsv
import sys, os
D=os.path.dirname(os.path.abspath(__file__))
p=lambda f: f if os.path.isabs(f) else os.path.join(D,f)
G=[int(x.rstrip('-?')) for l in open(p(sys.argv[1])) if not l.startswith('#') for x in l.split()]
rows=[]
for ln,l in enumerate(open(p(sys.argv[2])),1):
    if l.startswith('#') or not l.strip(): continue
    r=l.rstrip('\n').split('\t')
    if len(r)!=4 or r[3] not in ('s','l','g','X'): print(f'line {ln}: bad row {r}'); continue
    rows.append((int(r[0]),[int(x.rstrip('-?')) for x in r[1].split()],r[2],ln))
rows.sort(); pos=0; bad=0
for i,nums,w,ln in rows:
    if i!=pos: print(f'line {ln}: starts at {i}, expected {pos} ({"gap" if i>pos else "overlap"})'); bad+=1
    if G[i:i+len(nums)]!=nums: print(f'line {ln}: {nums} != text {G[i:i+len(nums)]} at {i} ({w})'); bad+=1
    pos=i+len(nums)
if pos!=len(G): print(f'end: covered to {pos} of {len(G)}'); bad+=1
print('OK' if not bad else f'{bad} problems', f'- {len(rows)} rows, {len(G)} groups')
