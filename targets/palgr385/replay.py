"""Key replay adapter (docs/_replay.py). The spelling is by sound, so both sides are respelled by sound before they are compared:
η ι υ ει οι = i, ω ο = o, αι ε = e, ου = w. Romanised because _replay.py keeps a-z only."""
import importlib.util, pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + '_decode', H/'decode.py'); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζθικλμνξοπρστφχψ', 'abgdezhiklmnxoprstfcq')); LAT['8'] = 'w'
def sound(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    s = re.sub('ου|αι|ει|οι|η|υ|ω', lambda m: {'ου': '8', 'αι': 'ε', 'ω': 'ο'}.get(m[0], 'ι'), s)
    return ''.join(LAT.get(c, c) for c in s)
def mechanical():
    """One token per sign; pairs of signs that make one sound (ου, ει) are joined so that they compare by sound."""
    out = []
    for ref, t in D.lines():
        w, i = [], 0
        val = lambda c: None if D.KEY.get(c, '?') == '?' else D.KEY[c]
        while i < len(t):
            a, b = val(t[i]), val(t[i+1]) if i + 1 < len(t) else None
            if a and b and a + b in ('ου', 'ει'): w.append((t[i] + '+' + t[i+1], sound(a + b))); i += 2
            else: w.append((t[i], a and sound(a))); i += 1
        out.append((ref, w))
    return [('note', [x for _, x in out])]
def reading():
    return {'note': ' '.join(sound(x) for l in D.rows('reading.txt') for x in l.split())}
