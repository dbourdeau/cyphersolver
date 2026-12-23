"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
rows = lambda f: [l.split('\t') for l in (HERE / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
KEY = {c: p for c, p in rows('key.tsv')}
DIVIDED = True
POLYPHONY = {}


def mechanical():
    words = ' '.join(b for _, b in rows('transcription.txt')).replace('QJTPUK ZPJYKE', 'QJTPUKZPJYKE').split()
    return [('telegram', [[(c, KEY[c]) for c in w] for w in words])]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8')
    return {'telegram': ' '.join(p.split('⟧')[0] for p in t.split('⟦')[1:3]).replace('[?', '[')}
