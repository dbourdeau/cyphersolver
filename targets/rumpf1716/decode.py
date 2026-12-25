"""Apply the two key tables to transcription.txt; nothing is corrected.
    python decode.py            write decryption.txt
    python decode.py --check    exit 1 unless the filed decryption is what the tables give
A number from the head of the table opens a column, which stays in force until the next one; any other number is a row.
key_1716.tsv: the whole French table (scan 0080). key_1712.tsv: the ten cells of the Dutch table (scan 0125) used here."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent


def key(name):
    k = {}
    for l in (H / name).read_text(encoding='utf-8').splitlines()[1:]:
        c, r, v = l.split('\t')
        for x in c.split('.'):
            k[int(x), int(r)] = v
    return k


KEYS = {'1716': key('key_1716.tsv'), '1712': key('key_1712.tsv')}
out = ['# transcription.txt with key_1716.tsv and key_1712.tsv applied by decode.py, nothing corrected. ( ) is clear text; < > is a column number with no row after it.']
year = None
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('=='):
        year = l[3:7]; K = KEYS[year]; cols = {c for c, _ in K}; out.append('== ' + l[3:13])
    elif year and l.startswith('#'):
        out.append('(' + l[1:].strip() + ')')
    elif l[:1].isdigit():
        col, used, line = None, True, []
        for n in map(int, l.split()):
            if n in cols:
                if not used: line.append('<%d>' % col)
                col, used = n, False
            else:
                line.append(K.get((col, n), '?')); used = True
        out.append(' | '.join(line))
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
