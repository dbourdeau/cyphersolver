"""Counts of the reading sheet, and a check that every word marked sure or probable stands, in order, in the key output.
usage: words.py <transcription> <reading_words.txt>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
val, kind = m.load_key()
txt, own = '', []
for n, t in m.live(m.rows(sys.argv[1])):
    v = val.get(t, '?')
    txt += ('<' + v.upper() + '>') if kind.get(t) == 'word' else v
txt = re.sub(r'<([A-Z ]+)>', lambda g: g[1], txt)
c = dict(sure=0, probable=0, restored=0, unresolved=0)
pos, bad, un = 0, [], []
low = re.sub(r'(.)\1+', r'\1', txt.lower())
for l in open(sys.argv[2], encoding='utf-8'):
    if l[0] == '#':
        continue
    n, *w = l.split()
    for x in w:
        x = x.rstrip('|')
        if x[0] == '[':
            c['unresolved'] += 1; un.append(n + ' ' + x); continue
        if x[-1] == '^':
            c['restored'] += 1; continue
        k = 'probable' if x[-1] == '~' else 'sure'
        c[k] += 1
        y = re.sub(r'(.)\1+', r'\1', x.rstrip('~').lower())
        i = low.find(y, max(0, pos - 1))
        if i < 0 or i - pos > 45:
            bad.append((n, x, low[pos:pos + 40]))
        else:
            pos = i + len(y)
tot = sum(c.values())
print(c, 'total', tot, '| exact key output %.1f %%' % (100 * (c['sure'] + c['probable']) / tot),
      '| sure or probable or restored %.1f %%' % (100 * (tot - c['unresolved']) / tot), '| sure %.1f %%' % (100 * c['sure'] / tot))
print('unresolved:', '; '.join(un))
print('sure or probable but not found in the key output:', bad)
