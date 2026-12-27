"""Key replay adapter (docs/_replay.py). Romanised because _replay.py keeps a-z only; one letter for one Greek letter, no respelling."""
import pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζηθικλμνξοπρστυφχψω', 'abgdezhjiklmnxoprstufcqw')) | {'θ': 'y'}
bare = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
rom = lambda s: ''.join(LAT.get(c, c) for c in bare(s))
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']

def mechanical():
    k = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
    return [('prayer', [[(t, rom(k[t]) if t in k else None) for l in rows('cipher.txt') for t in l.split()[1:]]])]

def reading():
    return {'prayer': rom(' '.join(rows('reading.txt')))}
