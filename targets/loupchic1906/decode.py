"""Decode the eight number groups of the "Ka" notices with key.txt and check the result.

Usage: python decode.py            (writes decode.txt next to this file and checks it)
Licence: MIT. Credit: chikchikchak. Written with Claude Code (Anthropic).
"""
import pathlib, re
here = pathlib.Path(__file__).parent
key = {}
for line in (here / 'key.txt').read_text(encoding='utf8').splitlines():
    if line and not line.startswith('#'):
        n, c = line.split(); key[int(n)] = c
assert sorted(key) == list(range(1, 31))
groups = re.findall(r'\((\d)\)\[([^\]]*)\]', (here / 'transcription.txt').read_text(encoding='utf8'))
assert [g for g, _ in groups] == list('12345678')
out, total = [], 0
for g, body in groups:
    toks = re.findall(r'\d+|[a-z]', body)          # letters printed in clear (the "m" of group 8) are kept as they are
    total += sum(t.isdigit() for t in toks)
    plain = ''.join(key[int(t)] if t.isdigit() else t for t in toks)
    out.append((g, plain, ' '.join(f'{t}={key[int(t)]}' if t.isdigit() else t for t in toks)))
expect = ['delondre', 'basseraitaruesanedideuseuresrelferideausitu', 'necris', 'telire',
          'faifeir', 'enrifourur', 'docteur', 'taime']
assert [p for _, p, _ in out] == expect, [p for _, p, _ in out]
assert total == 91
(here / 'decode.txt').write_text(
    '# Mechanical decode of the eight groups with key.txt; nothing emended. Produced by decode.py.\n'
    + ''.join(f'({g}) {pairs}\n    -> {p}\n' for g, p, pairs in out), encoding='utf8', newline='\n')
print('\n'.join(f'({g}) {p}' for g, p, _ in out)); print(total, 'numbers decoded; matches the expected letters')
