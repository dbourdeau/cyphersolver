"""Adapter for docs/_replay.py: key.tsv applied to transcription_a.txt and transcription_b.txt, against reading_a.md and reading_b.md.

Unit = one three-letter group of the telegram. Its value is found in two steps, both in key.tsv: the group is turned
back (the clerk wrote the Persian group left to right in Latin letters) and each letter changed by the table of its
document (part 1); the Persian group is then looked up among the code values (part 2), which copy Nasikh al-rumuz
(Tehran 1901). A group with no value there (not a valid code, or not looked up) has none; so has a left-over letter
of a 14- or 16-letter line.

The readings are in Persian. docs/_replay.py compares ASCII letters only, so key values and readings are both written
in one fixed Latin code (LAT, digraphs start with x), only for the comparison. Labels: <doc>-L<line>, one per line of
the sheet, read from the "Line by line" section of each reading.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_a.txt, transcription_b.txt', 'reading': 'reading_a.md, reading_b.md'}
LAT = {'ا':'a','آ':'a','أ':'a','ب':'b','پ':'p','ت':'t','ث':'xs','ج':'j','چ':'xc','ح':'h','خ':'xk','د':'d','ذ':'xz','ر':'r','ز':'z','ژ':'xj','س':'s','ش':'c','ص':'xp','ض':'xd','ط':'u','ظ':'xo','ع':'o','غ':'xg','ف':'f','ق':'q','ک':'k','گ':'g','ل':'l','م':'m','ن':'n','و':'w','ؤ':'w','ه':'e','ی':'y','ئ':'y','ء':''}
lat = lambda s: ''.join(LAT.get(c, c) for c in s)
def key():
    tab, code, part = {}, {}, 1
    for l in P('key.tsv').splitlines():
        if l.startswith('# Part 2'): part = 2
        if not l or l[0] == '#' or l.startswith(('table\t', 'code\t')): continue
        f = l.split('\t')
        if part == 1: tab.setdefault(f[0], {})[f[1]] = f[2]
        else: code[f[0]] = f[1]
    return tab, code
def mechanical():
    tab, code = key(); out = []
    for d in 'ab':
        for l in P('transcription_%s.txt' % d).splitlines():
            if not l or l[0] == '#': continue
            lab, g = l.split(); words = []
            n = len(g) - len(g) % 3
            for i in range(0, n, 3):
                x = g[i:i+3]; c = ''.join(tab[d].get(y, '?') for y in x[::-1]); w = code.get(c)
                words.append([(x, lat(w).replace(' ', '') if w else None)])
            if g[n:]: words.append([(g[n:], None)])
            out.append(('%s-%s' % (d, lab), words))
    return out
def reading():
    out = {}
    for d in 'ab':
        sec = P('reading_%s.md' % d).split('## Line by line', 1)[1]
        for m in re.finditer(r'^(L\d+): (.*)$', sec, re.M):
            out['%s-%s' % (d, m.group(1))] = lat(m.group(2))
    return out
