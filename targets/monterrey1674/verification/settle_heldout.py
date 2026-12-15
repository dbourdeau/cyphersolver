"""Settle the held-out 8 Apr 1674 cipher (one copy, f. 253r-v, two blind readers H1 and H2).
Rule (consensus2.py with two readings): pivot = the reading with fewer [lost]/?? (H1: 4, H2: 6 by their notes);
the other reading replaces a pivot group only where the pivot has [lost]/??; strike ties keep the pivot.
Clear passages (braces) become '|'. Output: one line of tokens in transcription form (before prep_tokens.py)."""
import sys, os, re, difflib
sys.path.insert(0, os.path.dirname(__file__))
from consensus2 import clean, cmpk  # noqa
def toks(path):
    out = []
    for line in open(path, encoding='utf-8'):
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 4 or not re.search(r'\d', parts[2] or ''):
            continue
        for t in re.findall(r'\{[^}]*\}|\S+', parts[3]):
            if t.startswith('{'):
                out.append('|')
            elif t in ('.', ',', '=', '-'):
                continue
            else:
                out.append(clean(t))
    return out
base = sys.argv[1]
A = toks(f'{base}/heldout_H1/copy_257R.tsv'); B = toks(f'{base}/heldout_H2/copy_257R.tsv')
ka = [cmpk(t) for t in A]; kb = [cmpk(t) for t in B]
sm = difflib.SequenceMatcher(None, [k.lstrip('~') for k in ka], [k.lstrip('~') for k in kb], autojunk=False)
res = list(A); agree = dis = filled = 0; log = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        agree += i2 - i1
        for d in range(i2 - i1):
            if ka[i1+d] != kb[j1+d]:
                log.append(('strike', A[i1+d], B[j1+d]))
    elif op == 'replace' and i2 - i1 == j2 - j1:
        for d in range(i2 - i1):
            if A[i1+d] in ('[lost]', '??') and B[j1+d] not in ('[lost]', '??'):
                res[i1+d] = B[j1+d]; filled += 1
            else:
                dis += 1
            log.append((op, A[i1+d], B[j1+d]))
    else:
        dis += max(i2 - i1, j2 - j1)
        log.append((op, ' '.join(A[i1:i2]), ' '.join(B[j1:j2])))
open(f'{base}/settle/heldout_settled_raw.txt', 'w').write(' '.join(res) + '\n')
with open(f'{base}/settle/heldout_H1_H2_diff.tsv', 'w') as f:
    for r in log: f.write('\t'.join(r) + '\n')
n = sum(1 for t in res if t != '|')
print(f'H1 {sum(1 for t in A if t!="|")} H2 {sum(1 for t in B if t!="|")} settled {n} base-agree {agree} disputed {dis} filled {filled} strike-diffs {sum(1 for r in log if r[0]=="strike")}')
