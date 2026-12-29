"""Key replay adapter (docs/_replay.py)."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']

def mechanical():
    k = dict(l.split('\t') for l in rows('key.tsv'))
    t = ' '.join(' '.join(l.split()[1:]) for l in rows('cipher.txt')).replace('- -', '')   # one word divided at the line end
    return [('note', [[(c, k.get(c)) for c in w] for w in t.split()])]

def reading():
    return {'note': ' '.join(rows('reading.txt'))}
