"""Rebuild the decryption and compare it with the cipher words of reading.md (between ** and **).
{x/y}: the reading has x, the key gives y ([32] for an open sign). Spaces and '-' in the reading are ours. Exit 1 on any unmarked difference."""
import re, sys
from common import load_key, parts, read
sys.stdout.reconfigure(encoding='utf-8')
k = load_key('key.tsv')
key = ''.join(k[x] if k[x] != '?' else f'[{x}]' for v in parts().values() for x in v)
runs = re.findall(r'\*\*(.+?)\*\*', read('reading.md').split('<!-- text -->')[1], re.S); words = [w for r in runs for w in r.replace('- ', '').split()]
text = ''.join(words); signs = re.sub(r'\{[^/{}]*/([^{}]*)\}', r'\1', text).lower()
marked = [w for w in words if '{' in w]
print(f'{len(words)} cipher words, {len(words) - len(marked)} verbatim from the signs, marked: {marked}')
if signs != key:
    i = next((i for i, (a, b) in enumerate(zip(signs, key)) if a != b), min(len(signs), len(key)))
    print('DIFFERENCE at', i, 'reading', signs[max(0, i-20):i+20], '| key', key[max(0, i-20):i+20]); sys.exit(1)
print('reading and key agree sign for sign')
