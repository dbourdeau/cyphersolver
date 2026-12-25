"""Decipher the telegrams with table.tsv.   python decode.py          write decryptions/
                                         python decode.py --check  compare with the files
Key word ABCDEF: the clear letter stands in row A; the letters of each cipher group are taken, in the same column, from rows
B, C, D, E, F (a sixth letter: row B again). Nothing is corrected. Lower case in the transcription = clear words, kept.
Lower case in the output = a cell of the table that was filled from these telegrams, not from the glossed ones."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
T = {l.split('\t')[0]: l.split('\t')[2].split() for l in (H / 'table.tsv').read_text(encoding='utf-8').splitlines() if not l.startswith(('#', 'row'))}


def group(kw, g):
    out = ''
    for i, c in enumerate(g):
        row = T[kw[1 + i % 5]]; up = [x.upper() for x in row]
        k = up.index(c); p = T[kw[0]][k].upper(); out += p.lower() if row[k].islower() else p
    return out


bad = n = 0
for f in sorted((H / 'transcriptions').glob('*.txt')):
    t = f.read_text(encoding='utf-8'); kw = re.search(r'key word ([A-Z]{6})', t)[1]
    body = '\n'.join(l for l in t.splitlines() if not l.startswith('#')); n += len(re.findall('[A-Z]', body))
    out = '# key word %s, table.tsv\n' % kw + re.sub(r'[A-Z]+', lambda m: group(kw, m[0]), body) + '\n'
    p = H / 'decryptions' / f.name
    if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != out
    else: p.parent.mkdir(exist_ok=True); p.write_text(out, encoding='utf-8', newline='\n')
print(n, 'cipher letters; files that differ:', bad); sys.exit(bool(bad))
