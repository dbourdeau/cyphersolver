"""Writes signs_units.txt (upright joined to the next sign), signs_units2.txt (to the sign before) and signs_null.txt (dropped)."""
def after(t):
    q = []; i = 0
    while i < len(t):
        if t[i] == 'A' and i + 1 < len(t) and t[i + 1] not in ('A', '|'): q.append('A' + t[i + 1]); i += 2
        else: q.append(t[i]); i += 1
    return q
def before(t):
    q = []
    for x in t:
        if x == 'A' and q and q[-1] != '|' and not q[-1].endswith('A'): q[-1] += 'A'
        else: q.append(x)
    return q
for fn, f in (('units', after), ('units2', before), ('null', lambda t: [x for x in t if x != 'A'])):
    with open(f'signs_{fn}.txt', 'w', newline='\n') as o:
        for l in open('transcription.txt'):
            h, *t = l.split(); print(h, *f(t), file=o)
