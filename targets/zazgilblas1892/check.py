"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))


def decode(s):
    # {clear words} stay as they are
    return ''.join(p if p[:1] == '{' else ''.join(K['map'].get(c, c) if c.islower() or not c.isalpha() else K['map'].get(c.lower(), c).upper() for c in p) for p in re.split(r'(\{[^}]*\})', s))


rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
out = '# Straight output of key.json over transcription.txt, nothing corrected.\n' + ''.join(f'{a}\t{decode(b)}\n' for a, b in rows)
f = H / 'decryption.txt'
if '--write' in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n')
print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
