"""Apply key.tsv to transcription.txt.   python decode.py [--check]"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if not l.startswith(('#', 'code')))
body = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
out = re.sub(r'\d{2,3}|[^\W\d]+', lambda m: ('[?%s]' % m[0] if K[m[0]] == '?' else '⟦%s⟧' % K[m[0]]) if m[0] in K else m[0], body)
out = '# key.tsv applied by decode.py; nothing corrected. [?word] = no value from a key source.\n' + out + '\n'
p = H / 'decryption.txt'
if '--check' in sys.argv: print('same' if p.read_text(encoding='utf-8') == out else 'DIFFERENT')
else: p.write_text(out, encoding='utf-8', newline='\n')
