"""Key replay adapter (docs/_replay.py). A bar over a sign ("-") marks an abbreviation; the letters it stands for are in [ ] in the reading."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'TZ': ['p'], 'SG': ['n']}   # TZ is b in labor and p in premia; SG is s three times and n once (magnus)
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l.strip() and l[0] != '#']

def mechanical():
    k = {r[0]: r[1].split(',')[0] for r in (l.split('\t') for l in rows('key.tsv')[1:])}
    signs = [t.rstrip('-') for l in rows('transcription.txt') for t in l.split() if t != '.']
    return [('p. 110', [[(s, k.get(s)) for s in signs if s != 'FM']])]

def reading():
    return {'p. 110': ' '.join(rows('reading.txt'))}
