"""python3 decode.py : applies key_own.tsv to both blind transcriptions, sign by sign, nothing corrected.
Writes nothing; prints the decode (A), the A/B differences and the signs that rest on one occurrence."""
import collections, difflib, pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H/'key_own.tsv').read_text(encoding='utf8').splitlines()[1:])
def load(n):
    out = []
    for l in (H/n).read_text(encoding='utf8').splitlines():
        m = re.match(r'L\d (.*)', l)
        if m: out.append([x.rstrip('?').replace('EQ7.', 'EQ7') for x in re.sub(r'\[clear:.*?\]', ' ', m[1]).split() if x != ':'])
    return out
A, B = load('transcription_A.txt'), load('transcription_B.txt')
n = same = 0
for i, (a, b) in enumerate(zip(A, B), 1):
    print(f'L{i}', ''.join(K[x] or '.' for x in a))
    s = difflib.SequenceMatcher(None, a, b, False)
    n += len(a); same += sum(m.size for m in s.get_matching_blocks())
    for t, i1, i2, j1, j2 in s.get_opcodes():
        if t != 'equal': print(f'   A/B differ, sign {i1+1}:', a[i1:i2], b[j1:j2])
c = collections.Counter(x for a in A for x in a)
print(f'signs {n}, A = B on {same} ({same/n:.4f}); distinct {len(c)}')
print('signs seen once:', ' '.join(f'{x}={K[x] or "null"}' for x in c if c[x] == 1))
