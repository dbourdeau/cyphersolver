"""Apply key.tsv to transcription.txt, nothing corrected. Clear words stand in { }, _ marks a break between cipher words
made in the reading, a number followed by ? has a doubtful digit, [..] cannot be read. An unknown number gives [number].
    python decode.py            writes decryption.txt
    python decode.py --check    compares, exit 1 when it differs"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
out = ['# transcription.txt with key.tsv applied by decode.py, nothing corrected']
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l or l.startswith('#'): continue
    lab, _, body = l.partition(': ')
    ws = []
    for w in re.findall(r'\{[^}]*\}|_|[^\s_{}]+', body):
        if w[0] == '{': ws.append(' ' + w + ' ')
        elif w == '_': ws.append(' ')
        elif w == '[..]': ws.append('[..]')
        else:
            v = K.get(w.rstrip('?'), '[' + w + ']')
            ws.append(' ' + v + ' ' if len(v) > 2 else v)
    out.append(lab + ': ' + re.sub(' +', ' ', ''.join(ws)).strip())
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
