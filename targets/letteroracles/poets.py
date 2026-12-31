"""The two poets' tables in al-Jabarti's chronicle (BnF Arabe 1863 and 1865): every sixth letter, set against the verses in clear beside the tables.

    python -X utf8 targets/letteroracles/poets.py

'_' = empty cell, '?' = blotted cell, [..] = a whole word written in one cell. Lam-alif inside a word is one cell, as in the tables. The feminine ending may be written ha or ta.
"""
import os, difflib
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: open(os.path.join(H, n), encoding='utf8').read()
def split(verse):
    out = []
    for w in verse.split():
        fem = w.endswith('ة'); w = w.strip('[]?').replace('ى', 'ي').replace('ة', 'ه').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ء', ''); i = 0
        while i < len(w):
            k = 2 if w[i:i + 2] == 'لا' else 1; out.append(w[i:i + k]); i += k
        if fem: out[-1] = 'هت'
    return out
shared = 0
for t in 'ab':
    v = [l.split(' ', 1)[1] for l in rd('reading_1863%s.txt' % t).splitlines()]
    tabs = {m: rd('transcription_%s%s.txt' % (m, t)).split() for m in ('1863', '1865')}
    x, y = tabs['1863'], tabs['1865']
    print('table', t, len(x), len(y), 'cells; the copies differ in', [(i // 12 + 1, i % 12 + 1, p, q) for i, (p, q) in enumerate(zip(x, y)) if p != q])
    wrong = {}
    for m, c in tabs.items():
        n = 0; bad = wrong[m] = set()
        for k in range(6):
            idx = [i for i in range(k, len(c), 6) if c[i] != '_' and c[i][0] != '[']; a, e = [c[i] for i in idx], split(v[k])
            s = ['هت' if p in 'هت' and j < len(e) and e[j] == 'هت' else p for j, p in enumerate(a)]
            sm = difflib.SequenceMatcher(None, s, e, autojunk=False)
            d = [(''.join(a[i:j]), ''.join(e[p:q])) for o, i, j, p, q in sm.get_opcodes() if o != 'equal']; n += sum(max(len(split(p)), len(split(q))) for p, q in d)
            bad |= {idx[g] for o, i, j, p, q in sm.get_opcodes() if o != 'equal' for g in range(i, j)}
            print(' ', m, k + 1, len(a), len(e), ''.join(a), d)
        print('  ', m, 'letters unlike the verse:', n)
    s = {i for i in wrong['1863'] & wrong['1865'] if x[i] == y[i]}; shared += len(s)
    print('  the same wrong letter in both copies:', len(s))
print('both tables:', shared)
