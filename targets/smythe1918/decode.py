"""Apply key.tsv to transcription.txt and compare with plain.txt: python decode.py [--write]
Several plain letters share one cipher letter, so the decryption gives every value: (ahkpz) = one of these letters, # = no value."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
key = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').split('\n')[1:] if l)
back = {}
for p, c in key.items(): back.setdefault(c, []).append(p)
def rows(f): return [l.split(' ', 1) for l in (H / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
plain = dict(rows('plain.txt'))
words = exact = read = letters = fit = 0
out, holes = [], []
for d, t in rows('transcription.txt'):
    c = re.findall('[a-z]+', t.lower()); p = plain[d].split()
    assert len(c) == len(p)
    out.append(d + ' ' + ' '.join(''.join('#' if x not in back else back[x][0] if len(back[x]) == 1 else '(' + ''.join(back[x]) + ')' for x in w) for w in c))
    for a, b in zip(c, p):
        sure = b[0] != '!'; b = b.strip('!')
        if a == 'h' and b == 'h': b = 'p'   # any of a h k p z
        e = ''.join(key[x] for x in b)
        words += 1; letters += len(a); fit += sum(x == y for x, y in zip(a, e)); exact += a == e; read += a == e and sure
        if a != e or not sure: holes.append(f'{d} {a}: key gives {e} for {b}' + ('' if sure else ' (doubtful)'))
head = f'# {exact} of {words} words are the key\'s output for the reading; {read} of {words} without the doubtful ones ({read / words:.3f}). {fit} of {letters} letters.'
print(head); print('\n'.join(holes))
if '--write' in sys.argv: (H / 'decryption.txt').write_text(head + '\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
