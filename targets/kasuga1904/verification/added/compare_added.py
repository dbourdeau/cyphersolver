"""Compare the two copies of the 64 messages added after the test.   python3 compare_added.py
copy1_words.tsv: first copy as it stood before the comparison. copy2_words.tsv: second copy, unchanged; it leaves out the signatures.
"""
import collections, difflib, pathlib
H = pathlib.Path(__file__).resolve().parent
SIGN = {'tamari', 'takenouchi', 'matsuo', 'iwamoto', 'mansuo'}
def load(f):
    d = collections.OrderedDict()
    for l in (H / f).read_text(encoding='utf-8').splitlines()[1:]:
        i, _, w = l.split('\t'); d.setdefault(i, []).append(w.replace('[?]', '').strip().lower())
    return d
a, b = load('copy1_words.tsv'), load('copy2_words.tsv')
print('words: copy 1', sum(map(len, a.values())), ' copy 2', sum(map(len, b.values())))
same = signed = 0; diff = []; extra = []
for t, x in a.items():
    y = b[t]
    while x[-1] in SIGN and x[-1] != y[-1]: x = x[:-1]; signed += 1
    for op, i, j, p, q in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == 'equal': same += j - i
        elif op == 'replace' and j - i == q - p: diff += [(t, u, v) for u, v in zip(x[i:j], y[p:q])]
        else: extra.append((t, x[i:j], y[p:q]))
print('signatures left out:', signed); print('same word', same, ' different', len(diff)); print('only in one copy, or split otherwise:')
for e in extra: print('  ', *e)
S = [l.split('\t') for l in (H / 'settled.tsv').read_text(encoding='utf-8').splitlines()[1:]]
print('all different words ruled on in settled.tsv:', sorted((s[1], s[3].lower(), s[4].lower()) for s in S if s[2].startswith('code word no')) == sorted(diff))
