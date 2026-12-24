"""Key replay for docs/_replay.py: the 1752 key applied to the digit groups of the letter.

groups.tsv has the key's value for each group (aaymeloglu/key.tsv) and the form used. The key lists several forms for
many entries (hand - lung/en, me - t/n/r, nicht - s) and leaves the choice to the reader; key.tsv lists them all, and
this script stops if a form is not one of them. 99 is replayed as the key gives it (man, er). 119 is not in the key, so the supplied
[und] is passed on as a hole.
"""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
SOURCES = {'key': 'aaymeloglu/key.tsv', 'transcription': 'units.txt', 'reading': 'reading.md'}
DIVIDED = False
POLYPHONY = {}
table = lambda f: list(csv.DictReader((HERE / f).open(encoding='utf-8'), delimiter='\t'))
KEY = {}
for r in table('aaymeloglu/key.tsv'):
    KEY[r['table'], r['code']] = {v for x in r['value'].split(' / ') for v in x.split('/')} | set(r['endings_listed'].split())


def mechanical():
    word = []
    for g in table('groups.tsv'):
        if g['form_used']:
            assert g['form_used'] in KEY[g['table'], g['code']], g
        word.append((g['code'], g['form_used'] or None))
    return [('letter', [word])]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf-8').split('\n\n', 2)[2]
    text = ' '.join(p.split('⟧')[0] for p in t.split('⟦')[1:])
    return {'letter': text.replace('[und]', '[..]')}
