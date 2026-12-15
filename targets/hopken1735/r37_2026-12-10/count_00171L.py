"""Strict word count of marked_00171L.txt: sure, probable ({..}), unread ([?..])."""
import pathlib, sys
p = pathlib.Path(__file__).with_name('marked_00171L.txt')
s = pr = u = 0
for line in p.read_text(encoding='utf-8').splitlines():
    if line.startswith('#') or not line.strip():
        continue
    for w in line.split()[1:]:
        if w.startswith('[?'):
            u += 1
        elif w.startswith('{'):
            pr += 1
        else:
            s += 1
t = s + pr + u
print(f'00171L cipher words: {s} sure, {pr} probable, {u} unread, of {t} total; strict {s} of {t} ({100*s/t:.1f}%)')
