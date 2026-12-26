"""Apply key.tsv to cut.txt (checked against transcription.txt): python decode.py [--write]
# = digits without a value. A word is whole when the key gives every pair of it and nothing had to be corrected (EMENDED)."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
key = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').split('\n')[1:] if l)
def rows(f): return [l.split(' ', 1) for l in (H / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
EMENDED = {('G02', 1): 'chateau (76 for 71)', ('G13', 2): 'restablir (64 for 62)', ('G13', 4): 'la written twice'}
printed = dict(rows('transcription.txt'))
n = whole = 0; out = []; holes = []
for g, t in rows('cut.txt'):
    assert t.replace(' ', '').replace('|', '') == printed[g], g
    ws = [''.join(key.get(p, '#') for p in w.split()) for w in t.split('|')]
    out.append(g + ' ' + ' '.join(ws))
    for i, x in enumerate(ws):
        n += 1; ok = '#' not in x and (g, i) not in EMENDED; whole += ok
        if not ok: holes.append(f'{g} {x} {EMENDED.get((g, i), "")}'.rstrip())
head = f'# {whole} of {n} cipher words whole ({whole / n:.3f}). # = digits without a value.'
print(head); print('\n'.join('hole ' + h for h in holes))
if '--write' in sys.argv: (H / 'decryption.txt').write_text(head + '\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
