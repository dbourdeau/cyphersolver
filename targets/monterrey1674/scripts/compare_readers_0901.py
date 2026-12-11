"""Compare reader H's blind transcription of the 1 Sep 1674 cipher with the 3 Dec settled text (RB2+RC+settler), line by line.
Usage (from the target folder): python3 -I scripts/compare_readers_0901.py transcription/settling/0901_settled_3dec.tsv transcription/raw/0901_cipher_H.tsv OUT.tsv key.tsv verification   (key only to flag whether a dispute changes the decode; written after the list)"""
import sys, re, difflib, os
sys.path.insert(0, sys.argv[5] if len(sys.argv) > 5 else '.')
from consensus2 import cmpk
from prep_tokens import prep
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        d[(f[0], f[1], int(f[2]))] = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if prep(t)]
    return d
S, H = load(sys.argv[1]), load(sys.argv[2])
key = {}
for l in open(sys.argv[4]):
    if not l.startswith('#'):
        c, v = l.rstrip('\n').split('\t')[:2]; key[c] = v
def val(ts): return ' '.join(key.get(prep(t), f'[{prep(t)}?]') if prep(t) not in ('?',) else '[?]' for t in ts)
out = open(sys.argv[3], 'w'); out.write('img\tside\tline\tposS\tS\tH\tsame_decode\tdecision\treason\n')
n = same = 0
for k in sorted(set(S) | set(H), key=lambda k: (k[0], k[1], k[2])):
    a, b = S.get(k, []), H.get(k, [])
    sm = difflib.SequenceMatcher(None, [cmpk(prep(t)) for t in a], [cmpk(prep(t)) for t in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        n += (i2 - i1) if op == 'equal' else 0
        if op == 'equal': same += i2 - i1; continue
        sd = 'yes' if val(a[i1:i2]) == val(b[j1:j2]) else 'no'
        out.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{i1}\t{" ".join(a[i1:i2])}\t{" ".join(b[j1:j2])}\t{sd}\t\t\n')
tot = sum(len(v) for v in S.values())
print(f'settled groups {tot}, H groups {sum(len(v) for v in H.values())}, identical {same}')
