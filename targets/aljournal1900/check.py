"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
KEYS = sorted(K['map'], key=len, reverse=True)


def run(s):
    out, i = '', 0
    while i < len(s):
        for k in KEYS:                                  # longest sign first
            if s[i:i + len(k)].lower() == k:
                v = K['map'][k]
                out += v.upper() if s[i].isupper() else v
                i += len(k)
                break
        else:
            out += s[i]
            i += 1
    return out


def decode(s):
    s = s.replace('~', '')                              # ~ marks a space or line break inside a word
    if K['order'] == 'notice backwards':
        s = s[::-1].translate(str.maketrans('{}', '}{'))
    parts = re.split(r'(\{[^}]*\})', s)                 # {clear words} stay as they are
    if K['order'] == 'words backwards':
        return ''.join(p if p[:1] == '{' else re.sub('[A-Za-z]+', lambda m: run(m[0][::-1]), p) for p in parts)
    return ''.join(p if p[:1] == '{' else run(p) for p in parts)


rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
out = '# Straight output of key.json over transcription.txt, nothing corrected.\n' + ''.join(f'{a}\t{decode(b)}\n' for a, b in rows)
f = H / 'decryption.txt'
if '--write' in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n')
print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
