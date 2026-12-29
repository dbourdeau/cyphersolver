"""python decode.py          write decryption.txt: transcription.txt with the values of key.tsv
python decode.py --check  exit 1 if decryption.txt is out of date"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = {r[0]: r[1] for r in (l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith(('# ', 'sign\t')))}


def one(s):
    s = s.lstrip('^').split('^')[0]
    if s in ('?', ''):
        return '_'
    v = KEY[s]
    return '|' if v == '-' else v.upper() or f'<{s}>'


out = []
for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('#'):
        continue
    k, c = line.split(':', 1)
    o = ''
    for s in re.findall(r'\{[^}]*\}|\S+', c):
        if s[0] == '{':
            o += f' {s} '
        elif s == '[..]':
            o += ' //'
        else:
            v = [one(x) for x in s.split('/')]
            o += v[0] if len(set(v)) == 1 else '(' + '/'.join(v) + ')'
    out.append(f'{k}: ' + re.sub(r'\s+', ' ', o).strip())
text = '# Made by decode.py. | = null, _ = sign not read, <x> = sign without a value, (a/b) = one of two, [ ] = clear abbreviation, { } = clear hand, // = torn edge.\n' + '\n'.join(out) + '\n'
f = HERE / 'decryption.txt'
if '--check' in sys.argv:
    sys.exit(f.read_text(encoding='utf-8') != text)
f.write_bytes(text.encode())
