"""Decode a bare letter with a key (key.tsv = key v3 since 3 Dec 2026; key v2 before) from two blind readings (or one). Output per run the decoded string with
markers: '·' between groups; [code?] code not in key; {A|B} readers disagree (both decoded); nulls dropped but counted.
Usage (from the target folder): python3 -I scripts/decode.py KEY OUT READING_A.tsv [READING_B.tsv]"""
import sys, os, re, difflib, collections
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'verification'))
from consensus2 import clean, cmpk
from prep_tokens import prep
def toks(path):
    out = []
    for line in open(path, encoding='utf-8'):
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 4 or not re.search(r'\d', parts[2] or ''):
            continue
        for t in re.findall(r'\{[^}]*\}|\S+', parts[3]):
            p = prep(t)
            if p: out.append(p if p != '|' else t)
    return out
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#'): continue
    c, v = l.rstrip('\n').split('\t')[:2]; key[c] = v
A = toks(sys.argv[3]); B = toks(sys.argv[4]) if len(sys.argv) > 4 else None
cnt = collections.Counter()
items = []  # (tokA, tokB or None)
if B is None:
    items = [(a, a) for a in A]
else:
    ck = lambda t: t if t.startswith('{') else cmpk(t)
    sm = difflib.SequenceMatcher(None, [ck(t) for t in A], [ck(t) for t in B], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            items += [(A[i1+d], B[j1+d]) for d in range(i2-i1)]
        elif op == 'replace' and i2-i1 == j2-j1:
            items += [(A[i1+d], B[j1+d]) for d in range(i2-i1)]
        else:
            items += [(a, None) for a in A[i1:i2]] + [(None, b) for b in B[j1:j2]]
def val(t):
    if t is None: return '∅'
    if t == '?': return '[?]'
    if t not in key: return f'[{t}?]'
    return key[t]
out = []
for a, b in items:
    if (a or '').startswith('{') or (b or '').startswith('{'):
        c = a if (a or '').startswith('{') else b
        out.append('\n' + c + '\n'); cnt['clear'] += 1; continue
    cnt['groups'] += 1
    same = a is not None and b is not None and cmpk(a) == cmpk(b) if B is not None else True
    if not same:
        cnt['disputed'] += 1
        out.append('{' + val(a) + '|' + val(b) + '}'); continue
    t = a
    if t == '?': cnt['illegible'] += 1; out.append('[?]'); continue
    if t not in key: cnt['not_in_key'] += 1; out.append(f'[{t}?]'); continue
    if key[t] == '': cnt['null'] += 1; continue
    cnt['decoded'] += 1; out.append(key[t])
s = '·'.join(out).replace('·\n', '\n').replace('\n·', '\n')
open(sys.argv[2], 'w').write(f'# {os.path.basename(sys.argv[3])}' + (f' + {os.path.basename(sys.argv[4])}' if B else '') + f'\n# counts: {dict(cnt)}\n' + s + '\n')
print(os.path.basename(sys.argv[2]), dict(cnt))
