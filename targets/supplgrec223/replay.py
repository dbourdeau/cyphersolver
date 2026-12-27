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
    """One token per sign; ου, οι and ευ, two signs each, are joined or respelled so that they compare by sound."""
    k = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
    out = {'riddles': [], 'address': []}
    for l in rows('cipher.txt'):
        ref, *gs = l.split(); w = out['riddles' if ref[0] == 'A' else 'address']
        t = [s.rstrip('?') for g in gs if g not in '.:' for s in g.split('+')]
        i = 0
        while i < len(t):
            if t[i:i+2] == ['o', 'v']: w.append(('o+v', 'w')); i += 2
            elif t[i:i+2] == ['o', 'i2']: w.append(('o+i2', 'i')); i += 2
            elif t[i:i+2] == ['e', 'v']: w += [('e', 'e'), ('v', 'b')]; i += 2
            else: w.append((t[i], sound(k[t[i]]))); i += 1
    return [(a, [b]) for a, b in out.items()]

def reading():
    t = (H/'reading.txt').read_text(encoding='utf8')
    p = {'riddles': r'Riddle 1[^\n]*\n(.*?)\nRiddle 2[^\n]*\n([^·]*)', 'address': r'Letter address[^\n]*\n(.*?)\n\n'}
    f = lambda s: ' '.join(sound(x) for x in s.replace('(?)', '').replace('᾽', '').replace('κ ', 'κ').split())
    return {a: f(' '.join(re.search(r, t, re.S).groups())) for a, r in p.items()}
