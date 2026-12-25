"""Apply key.tsv to transcription.txt; nothing is corrected. Letters are plain numbers; for a word code every value that
the marked lists give is shown in { }, because the print leaves the marks out.
    python decode.py | python decode.py --check"""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
K, W = {}, {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    m, c, v = l.split('\t')
    if m == 'none': K[c] = v
    else: W.setdefault(c, []).append(v)
out = ['# transcription.txt with key.tsv applied by decode.py, nothing corrected; { } holds every value of a word code.']
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('=='): out.append(l)
    elif l and not l.startswith('#'):
        ws = []
        for w in l.split('|'):
            n = w.split()
            ws.append('{%s: %s}' % (n[0], ' / '.join(W.get(n[0], ['no value']))) if len(n) == 1 else ''.join(K.get(x, '?') for x in n))
        out.append(' '.join(ws))
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
