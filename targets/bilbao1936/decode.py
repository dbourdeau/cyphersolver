"""Apply key.tsv to transcription.txt: python decode.py [--write]"""
import collections, sys
from pathlib import Path
H = Path(__file__).resolve().parent
key = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').split('\n')[1:] if l)
rows = [l.split(' ', 1) for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
out = [d + ' ' + ''.join(key[x] for x in t.split()) for d, t in rows]
n = collections.Counter(x for _, t in rows for x in t.split())
head = f'# {sum(n.values())} numbers, {len(n)} different, {sum(v == 1 for v in n.values())} used once; every number has one letter (LL is one unit).'
print(head); print('\n'.join(out))
if '--write' in sys.argv: (H / 'decryption.txt').write_text(head + '\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
