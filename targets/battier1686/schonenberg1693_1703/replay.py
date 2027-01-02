"""Key replay for the three letters (docs/_replay.py): the code book values of key.tsv and the book's letter table (both in decode.py)
applied to the three transcriptions."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as D
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1693.txt, transcription_1700.txt, transcription_1703.txt',
           'reading': 'reading_1693.md, reading_1700.md, reading_1703.md'}

def mechanical():
    k = D.key()
    return [(y, [[(g, D.value(g, k).strip('<>'))] for _, gs in D.tokens(y) for g in gs]) for y in D.YEARS]

def reading():
    return {y: (D.H / f'reading_{y}.md').read_text(encoding='utf8').strip().splitlines()[-1] for y in D.YEARS}
