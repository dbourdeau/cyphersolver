"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))


decode = lambda s: ''.join(s[r + c] for r in range(0, len(s), 17) for c in K['order'])


rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
out = '# Straight output of key.json over transcription.txt, nothing corrected.\n' + ''.join(f'{a}\t{decode(b)}\n' for a, b in rows)
f = H / 'decryption.txt'
if '--write' in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n')
print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
