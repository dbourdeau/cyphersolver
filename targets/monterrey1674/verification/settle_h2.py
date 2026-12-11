"""Settle the 27 Sep 1674 held-out cipher (f. 273r-v) from the two frozen blind readings.
Pivot = R_B (both readings have 3 [lost] and 0 ??; tie broken by fewer '?' marks: B 22, A 34).
Each dispute block of disputes_h2.py takes the reading chosen on the image in h2_settle_decisions_v2.tsv.
Output: heldout_settled_raw_v2.txt (tokens in transcription form, clear passages as '|')."""
import csv, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'disputes_h2.py')).read().split("rows = []")[0])
dec = {int(r['n']): r['choice'] for r in csv.DictReader(open('h2_settle_decisions_v2.tsv'), delimiter='\t')}
out = []; n = 0; changed = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        out += [t[0] for t in B[j1:j2]]; continue
    n += 1
    if dec[n] == 'A':
        out += [t[0] for t in A[i1:i2]]; changed += 1
    else:
        out += [t[0] for t in B[j1:j2]]
res = []
for t in out:
    if t == '|' and res and res[-1] == '|': continue
    res.append(t)
open('heldout_settled_raw_v2.txt', 'w').write(' '.join(res) + '\n')
print(f'dispute blocks {n}; taken from A {changed}; settled groups {sum(1 for t in res if t != "|")}')
