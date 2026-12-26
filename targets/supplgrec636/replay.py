"""Key replay adapter (docs/_replay.py). The writer spells by sound, so the normalised reading is respelled by sound before the
comparison: η ι υ ει οι = i, ω ο = o, αι ε = e, ου = w, one consonant for two. Romanised because _replay.py keeps a-z only."""
import pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζθικλμνξοπρστφχψ', 'abgdezhiklmnxoprstfcq')); LAT['8'] = 'w'
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']

def sound(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    s = re.sub('ευ', 'εβ', s)
    s = re.sub('ου|αι|ει|οι|η|υ|ω', lambda m: {'ου': '8', 'αι': 'ε', 'ω': 'ο'}.get(m[0], 'ι'), s)
    s = re.sub(r'([βγδζθκλμνξπρστφχψ])\1', r'\1', s)
    return ''.join(LAT.get(c, c) for c in s)

def mechanical():
    k = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
    out = []
    for l in rows('cipher.txt'):
        ref, *g = l.split(); w = []; g = [x for x in g if x != '/']
        i = 0
        while i < len(g):
            if g[i:i+2] == ['λ', 'χ']: w.append(('λ+χ', 'w')); i += 2
            else: w.append((g[i], sound(k[g[i]]))); i += 1
        out.append((ref, [w]))
    return out

def reading():
    q = re.findall('«(.*?)»', '\n'.join(rows('reading.txt')))
    return {f'P{i}': ' '.join(sound(x) for x in s.split()) for i, s in enumerate(q, 1)}
