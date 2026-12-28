"""python3 decode.py          writes decryption-<n>.txt for the five telegrams
python3 decode.py --check  compares them
The figure stream is cut into four-figure codes from the first figure, as in ../../decode.py. [ab] = a doubtful figure, the
first one is used; ? = not legible; _ = missing on the form. Codes without a value in key.tsv print ?.
C? = the value is sure, but a figure of the code is doubtful: a hole. P? = a probable value on a doubtful figure: a hole."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
key = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    p = l.split('\t')
    if p[0].isdigit(): key[p[0]] = p[1:3]
bad = 0
for n in ('8567', '8568', '8570', '8571', '8573'):
    s = ''.join(l for l in (H / f'transcription-{n}.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    figures = re.findall(r'\[[^\]]*\]|[\d?_]', s)
    out = f'# Catalogue {n}: key.tsv applied by decode.py to transcription-{n}.txt. code, character, grade (C = sure; C? = sure value, doubtful figure, a hole; P = probable, a hole; P? = probable value, doubtful figure, a hole; ? = no value). [ab] = doubtful figure, the first one is used.\n'
    for i in range(0, len(figures), 4):
        c = figures[i:i + 4]; used = ''.join(f.strip('[]')[0] for f in c)
        char, grade = key.get(used, ('?', '')) if len(c) == 4 and used != '0000' else ('(padding)', '')
        if grade and '[' in ''.join(c): grade += '?'
        out += '\t'.join((''.join(c), char, grade)) + '\n'
    f = H / f'decryption-{n}.txt'
    if '--check' in sys.argv: bad += not f.exists() or f.read_text(encoding='utf-8') != out
    else: f.write_text(out, encoding='utf-8', newline='\n')
print('files that differ:', bad); sys.exit(bool(bad))
