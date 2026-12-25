"""Check the clues of the colophon: letters, vowels, consonants and the sum of the Slavonic numerals (key.tsv: letter, value).
This puzzle gives sums, so the key cannot be run forwards: names are proposed and tested.
    python decode.py            writes decryption.txt
    python decode.py --check    compares, exit 1 when it differs"""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = {a: int(b) for a, b in (l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])}
VOW = set('аеиоуіѡѣыюя')
CLUES = [('name', 'самуилъ', 7, 3, 3, 679), ('patronymic', 'григорьевичъ', 12, None, None, 389), ('surname', 'спірідѡновъ', 11, 4, 6, 1326)]
out = ['# proposed names tested against the clues by decode.py: letters, vowels, consonants without the hard sign, sum']
for lab, w, n, v, c, s in CLUES:
    L, S = len(w), sum(K[x] for x in w)
    vv, cc = sum(x in VOW for x in w), sum(x not in VOW and x not in 'ъь' for x in w)
    fits = L == n and S == s and v in (None, vv) and c in (None, cc)
    out.append(f'{lab}: {w} letters {L} vowels {vv} consonants {cc} sum {S} ' + ('fits' if fits else 'DOES NOT FIT'))
out.append('total: 679 + 389 + 1326 = %d, printed 7334' % (679 + 389 + 1326))
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
