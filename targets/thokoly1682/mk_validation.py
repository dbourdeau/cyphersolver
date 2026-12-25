"""Write validation.tsv (cipher sign, letter value) for docs/_validate.py from key.tsv and transcription.txt.

Usage: python mk_validation.py
40, 50 and 60 belong to both number series; DOUBLE gives the value the reading takes at each of the 18 places, in text
order ('?' for the last sign of "tet mee", which the reading does not settle). 3000, 400 and 36 are left out ('?').
"""
import pathlib, re
from decrypt import load_key

HERE = pathlib.Path(__file__).resolve().parent
DOUBLE = 'b d e d e f m m m f b ? e m f m d b'.split()

key, picks = load_key(), iter(DOUBLE)
out = ['# model: hu-modern', '# source: transcription.txt with key.tsv; mk_validation.py',
       '# note: 3000, 400, 36 and the last sign of "tet mee" left out; clear words left out']
for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('#') or not line.strip(): continue
    body = re.sub(r'\[[^\]]*\]', ' ', line.split(None, 1)[1])
    for tok in re.findall(r'\d+', body):
        vals = [v for v, _ in key[int(tok)]]
        if len(vals) > 1:
            v = next(picks)
            assert v == '?' or v in vals, (tok, v)
        else:
            v = '?' if tok in ('3000', '400', '36') else vals[0]
        out.append(tok + '\t' + v)
assert next(picks, None) is None
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(out) - 3, 'signs')
