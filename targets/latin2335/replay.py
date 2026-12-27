"""Key replay adapter (docs/_replay.py)."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'f': ['f']}  # b f k p x may also be themselves; once here, the first f of fbtftxr
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']

def mechanical():
    k = dict(l.split('\t') for l in rows('key.tsv'))
    return [('line', [[(c, k.get(c)) for c in w] for l in rows('cipher.txt') for w in l.split()[1:]])]

def reading():
    return {'line': ' '.join(rows('reading.txt'))}
