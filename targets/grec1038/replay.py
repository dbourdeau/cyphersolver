"""Key replay adapter (docs/_replay.py). The cipher spells by sound, so the normalised reading is respelled by sound before
the comparison: η ι υ ει οι = i, ω ο = o, αι ε = e, ου = w, one consonant for two, and πιῇ = πι. Romanised because _replay.py keeps a-z only."""
import pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the points divide syllables, not words
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
LAT = dict(zip('αβγδεζθικλμνξοπρστφχψ', 'abgdezhiklmnxoprstfcq')); LAT['8'] = 'w'

def sound(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    s = re.sub('ου|αι|ει|οι|η|υ|ω', lambda m: {'ου': '8', 'αι': 'ε', 'ω': 'ο'}.get(m[0], 'ι'), s)
    s = re.sub(r'([βγδζθκλμνξπρστφχψ])\1', r'\1', s)
    if s == 'πιι': s = 'πι'
    return ''.join(LAT.get(c, c) for c in s)

def mechanical():
    key = {a: b for a, b, *_ in (l.split('\t') for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0] != '#')}
    out = {}
    for l in (H/'cipher.txt').read_text(encoding='utf8').splitlines():
        if not l or l[0] == '#': continue
        ref, *gs = l.split()
        if ref == 'A05': continue        # one syllable inside a plain-letter line, αν{θρο}πον, in cleartext.txt
        for g in gs:
            w = []
            for part in re.findall(r'\{.*?\}|.', g):
                if part[0] == '{': w += [(None, sound(c)) for c in part[1:-1]]
                else: w.append((part, sound(key[part]) if part in key else None))
            out.setdefault(ref[0], []).append(w)
    return list(out.items())

def reading():
    body = re.split(r'\n# Places', (H/'reading.txt').read_text(encoding='utf8'))[0]
    out = {}
    for m in re.finditer(r'^([ABC]) \(lines[^\n]*\n(.*?)(?=^[ABC] \(|\Z)', body, re.S | re.M):
        t = re.sub(r'\{.*?\}|\(\?\)', '', m[2], flags=re.S).replace('ν<ν>', 'ν').replace('δε<μέ>νη', 'δ<εμ>ένη')   # same letters, bracket moved for the aligner
        t = t.replace('ʹ', '')
        t = re.sub(r'\[\?\]', '[..]', t).replace('<', '[').replace('>', ']').replace('μ. ζ', 'μζ')
        out[m[1]] = ' '.join(sound(w) for w in t.split())
    return out
