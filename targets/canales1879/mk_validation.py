"""Writes validation.tsv for docs/_validate.py: every cipher group of transcription.txt with its letter.

The letter is the key's (key.tsv), or the one in square brackets in reading.md where the group is one figure off;
88 87 84 is unread. Letters in square brackets differ from the key. Clear words between cipher words are left out."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
key = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:])
FIX = {'76 67 68 63 69 97 25': 'recibos', '35 74 49 14 86 33 77 86 14 28': 'anteriores',
       '17 15 25 29 35 34 77 45': 'gastados', '76 14 10 48 74 12 13 18 33 77 87': 'refundicion',
       '81 34 86 36 58 32 33 83 52 14': ['p', 'e', 'r', 'j', 'u', 'd', 'i', 'q', 'u', 'e'],
       '17 16 15 79': 'gral', '32 33 84 34 84 87': 'dinero', '14 42 13 19 15 76': 'evitar', '88 87 84': '???'}
out = ['# model: es-modern', '# source: transcription.txt, key.tsv, reading.md',
       '# note: [x] = letter that differs from the key (reading.md); clear words are left out']
for t in (H / 'transcription.txt').read_text(encoding='utf8').split('\n## ')[1:]:
    t = re.sub(r'\[p\. \d+\]', '', t.split('\n', 1)[1])
    for part in re.split(r'(\{[^}]*\})', t):
        if part.startswith('{'):
            w = part[1:-1]
            g = [x for x in w.split() if x.isdigit()]
            v = FIX.get(' '.join(g)) or [key[x] for x in g]
            assert len(v) == len(g), w
            out += [f'{a}\t{b if b in ("?", key.get(a)) else "[" + b + "]"}' for a, b in zip(g, v)]
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
