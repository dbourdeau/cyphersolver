"""Key replay adapter (docs/_replay.py)."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'c': ['c'], 'g': ['g'], 'l': ['l'], 'q': ['q']}  # c g l q may also be themselves: 13 places, decode.py
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']

def mechanical():
    k = dict(l.split('\t') for l in rows('key.tsv'))
    return [('lines', [[(c, k.get(c)) for c in w if c != '~'] for l in rows('cipher.txt') for w in l.split()[1:]])]

def reading():
    # the note reads "dum e", then a gap; que is written on to the next word twice; dn~q is the abbreviation of domino
    return {'lines': ' '.join(rows('reading.txt')).replace('e[...]', 'e').replace('que loquor', 'queloquor').replace('que recordor', 'querecordor').replace('domino', 'd[omi]no')}
