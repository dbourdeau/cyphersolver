"""Decode the observed body from saved page labels, without consulting the crib."""
import csv
from pathlib import Path

d=Path(__file__).resolve().parent
with (d.parent/'sunyatsen/tw.csv').open(encoding='utf-8') as f:
    book={r['code']:r['character'] for r in csv.DictReader(f)}
with (d/'pages.tsv').open() as f:
    pages={r['wire_prefix']:(int(r['standard_hundreds']),int(r['displacement']))
           for r in csv.DictReader(f,delimiter='\t')}
wire=''.join((d/'transcription.txt').read_text().split())
assert len(wire)==265 and wire[-1]=='0'
def decode(c):
    q,k=pages[c[:2]]
    row,col=('1234567890'.index(n) for n in c[2:])
    return book[f'{100*q+10*row+col+1-k:04}']
body=''.join(decode(wire[i:i+4]) for i in range(24,260,4))
print(body)
assert body==''.join(c for c in (d/'reading.md').read_text().splitlines()[4] if '\u4e00'<=c<='\u9fff')
assert body==''.join(line.split()[2] for line in (d/'decryption.txt').read_text().splitlines()[6:65])
print('59 characters agree with the reading and line-by-line output.')
