"""Apply key.tsv to transcription.txt; the page is the group without its last two figures.   python decode.py [--check]"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'group')): continue
    g, p, r, w = l.split('\t'); assert (int(g[:-2]), int(g[-2:])) == (int(p), int(r)); K[g] = w
body = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
out = '# key.tsv applied by decode.py; nothing corrected\n' + re.sub(r'(?<![\d/])\d{3,5}(?![\d/])', lambda m: '⟦%s⟧' % K[m[0]] if m[0] in K else m[0], body) + '\n'
p = H / 'decryption.txt'
if '--check' in sys.argv: print('same' if p.read_text(encoding='utf-8') == out else 'DIFFERENT')
else: p.write_text(out, encoding='utf-8', newline='\n')
