"""Compare the two independent copies of the code words.   python3 compare_copies.py
copy1_words.tsv: first copy as it stood before the comparison (names of the signers included).
copy2_words.tsv: second copy, unchanged. It exchanged the labels TK00/TK29 and PS14a/PS14b; they are put back here.
"""
import collections, difflib, pathlib
H = pathlib.Path(__file__).resolve().parent
SWAP = {'TK00': 'TK29', 'TK29': 'TK00', 'PS14a': 'PS14b', 'PS14b': 'PS14a'}
SIGN = {'takenouchi', 'tamari', 'hagoromo'}
def load(f):
    d = collections.OrderedDict()
    for l in (H / f).read_text(encoding='utf-8').splitlines()[1:]:
        i, _, w = l.split('\t'); d.setdefault(i, []).append(w.replace('[?]', '').strip().lower())
    return d
a, b = load('copy1_words.tsv'), load('copy2_words.tsv')
b = {SWAP.get(k, k): v for k, v in b.items()}
print('words: copy 1', sum(map(len, a.values())), ' copy 2', sum(map(len, b.values())))
signed = common = 0; diff = []; extra = []
for k, x in a.items():
    if x[-1] in SIGN and x[-1] != b[k][-1]: x = x[:-1]; signed += 1
    for op, i, j, p, q in difflib.SequenceMatcher(None, x, b[k], autojunk=False).get_opcodes():
        if op == 'equal': common += j - i
        elif op == 'replace' and j - i == q - p: diff += [(k, *t) for t in zip(x[i:j], b[k][p:q])]
        else: extra.append((k, x[i:j], b[k][p:q]))
print('signatures only in copy 1:', signed); print('only in one copy:', extra)
print('same word', common, ' different', len(diff))
for d in diff: print('  ', *d)
S = [tuple(l.split('\t')[:3]) for l in (H / 'settled.tsv').read_text(encoding='utf-8').splitlines()[1:]]
print('all differences ruled on in settled.tsv:', sorted(S) == sorted(diff))
