"""Key replay adapter (docs/_replay.py). Both sides are written letter for letter in Latin letters, because _replay.py keeps a-z only.
Letters inside ( ) in the reading are abbreviations written out (the usual short form of the word for God); they are left out of the comparison."""
import importlib.util, pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + '_decode', H/'decode.py'); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζηθικλμνξοπρστυφχψω', 'abgdezhqiklmnxoprstufcyw'))
def rom(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    return ''.join(LAT.get(c, c) for c in s)
def mechanical():
    out = []
    for ref, g in D.lines():
        for x in g:
            if x == '/': continue
            v = D.value(x)
            out.append((x if D.enciphered(x) else None, None if v == '?' else rom(v)))
    return [('text', [out])]
def reading():
    t = re.sub(r'\([^)]*\)', '', ' '.join(D.rows('reading.txt')))
    return {'text': ' '.join(rom(x) for x in t.split())}
