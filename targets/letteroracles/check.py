"""Count words and compare every reading with the letters the rule gives (letters of a reading inside [ ] are corrections).

Final ya / alif maqsura and carriers are written as in the table. Rotations are allowed: an answer may begin in the middle of its row.
"""
import os, re, difflib
from decode import answers, STEP
H = os.path.dirname(os.path.abspath(__file__))
F = str.maketrans({'ى': 'ي'})
tot = [0, 0, 0, 0]
for n in STEP:
    w = h = cor = bad = 0
    for l, a in zip(open(os.path.join(H, 'reading_%s.txt' % n), encoding='utf8'), answers(n)):
        t = re.sub(r'^\d+ |/', '', l.strip()); w += len(t.split()); h += t.count('[..]')
        t = t.replace('[..]', ' '); f = [bool(x) for x in []]
        s, m, d = '', [], False
        for c in t:
            if c == '[': d = True
            elif c == ']': d = False
            elif c != ' ': s += c; m.append(d)
        s = s.translate(F); a = ''.join(a).translate(F)
        best = max((difflib.SequenceMatcher(None, s, a[i:] + a[:i], autojunk=False).ratio(), -i) for i in range(len(a)))
        r = a[-best[1]:] + a[:-best[1]]
        for op, i, j, p, q in difflib.SequenceMatcher(None, s, r, autojunk=False).get_opcodes():
            if op == 'equal': continue
            if i < j and all(m[i:j]): cor += j - i
            else: bad += 1; print('   unmarked', n, l.split()[0], op, s[i:j], '<-', r[p:q])
        cor += 0
    print(n, 'words', w, 'unread', h, 'corrected letters', cor, 'other differences', bad)
    tot = [x + y for x, y in zip(tot, (w, h, cor, bad))]
print('all', tot)
