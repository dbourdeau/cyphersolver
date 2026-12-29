"""python decode.py          write decryption.txt: every cipher line of transcription.txt with the values of key.tsv
python decode.py --check  exit 1 if decryption.txt is out of date; print the agreement with period_text.txt"""
import difflib
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith(('#', 'sign')))


def lines(name):
    return [l.split(':', 1) for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def value(s):
    return KEY.get(s) or KEY.get(re.sub(r"['.?]+$", '', s))


def letters(t):
    """one form for spellings: no accents, no h, v/u = b, y = i, doubled letters once"""
    t = ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'\[[^\]]*\]', '', t.lower())) if unicodedata.category(c) != 'Mn')
    return re.sub(r'(.)\1+', r'\1', re.sub(r'[^a-z]', '', t).replace('h', '').translate(str.maketrans('vuy', 'bbi')))


out, n = [], 0
for k, c in lines('transcription.txt'):
    v = [value(s) or f'<{s}>' for s in re.sub(r'\[[^\]]*\]', '', c).split()]
    n += len(v)
    out.append(f'{k}: ' + ' '.join(v))
text = '# transcription.txt with the values of key.tsv, made by decode.py. - = null, <x> = no value.\n' + '\n'.join(out) + '\n'
f = HERE / 'decryption.txt'
if '--check' in sys.argv:
    a = letters(' '.join(l.split(':', 1)[1].replace('-', '') for l in out))
    b = letters(' '.join(t for _, t in lines('period_text.txt')))
    print(f'{n} signs, {len(KEY)} different, agreement {difflib.SequenceMatcher(None, a, b, autojunk=False).ratio():.3f}')
    sys.exit(f.read_text(encoding='utf-8') != text)
f.write_bytes(text.encode())
