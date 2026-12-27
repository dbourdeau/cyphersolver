"""Apply key.tsv to transcription.txt. python decode.py writes decryption.txt; --check compares. Standard library only."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
o = ['# Output of the key; cipher words in capitals.', '']; n = m = 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    if l.startswith('@'): o += [l, '']; continue
    r = []
    for t in re.findall(r'\{[^}]*\}|\d+', l):
        if t[0] == '{': r.append(t[1:-1])
        else: n += 1; m += t in K; r.append(K.get(t, '(' + t + ')').upper())
    o += [' '.join(r), '']
s = '\n'.join(o).rstrip() + '\n'; f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS', f'{m} of {n} cipher words'); sys.exit(not ok)
f.write_text(s, encoding='utf-8', newline='\n'); print(f'{m} of {n} cipher words')
