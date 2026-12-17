"""Replay of the column order for SALAMBO radiogram 502, Berlin to Moscow, 16 November 1920 (issue #2243).
Run from the repository root: python targets/salambo502_1920/replay.py"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
lines = [l for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
cipher = ''.join(''.join(lines).split())
order = [int(l.split()[1]) for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0].isdigit()]
cipher = cipher[:325] + '-' * 50 + cipher[325:895] + '-' * 5 + cipher[895:]   # provisional gap placement, see key.tsv
w = len(order); assert sorted(order) == list(range(1, w + 1))
plain = [''] * len(cipher); it = iter(cipher)
for col in order:
    for i in range(col - 1, len(plain), w): plain[i] = next(it)
t = ''.join(plain)
rows = [t[i:i + w].replace('?', '[?]').replace('-', '[-]') for i in range(0, len(t), w)]
want = [l[3:] for l in (HERE / 'rows.txt').read_text(encoding='utf-8').splitlines() if l and l[0].isdigit()]
print(len(cipher), 'positions,', len(rows), 'rows;', sum(a == b for a, b in zip(rows, want)), 'of', len(want), 'rows equal rows.txt')
