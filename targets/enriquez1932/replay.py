"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
rows = lambda f: [l.split('\t') for l in (HERE / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
KEY = {c: p for c, p in rows('key.tsv')}
DIVIDED = False
POLYPHONY = {}


def mechanical():
    return [('telegram', [[(c, KEY.get(c)) for g in rows('transcription.txt') for c in g[0].replace(' ', '')]])]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8')
    return {'telegram': t.split('⟦')[1].split('⟧')[0].replace('[?', '[')}
