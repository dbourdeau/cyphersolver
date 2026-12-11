"""Replay 7 January selections before and after the Strozzi control."""
from pathlib import Path
from hashlib import sha256
import csv

HERE = Path(__file__).resolve().parent
DONOR = HERE.parent / 'grilinzone_donor_frozen.tsv'
assert sha256(DONOR.read_bytes()).hexdigest() == '9544a4345e6df8332c34b979939d01b872773318184ae3395b5029e291da1566'
with DONOR.open(encoding='utf-8') as stream:
    key = {r['alias']:r['value'] for r in csv.DictReader(stream,delimiter='\t')}
donor = dict(key,a='u')
jan15 = dict(donor, p='q', R='r', f='f', v='v')
jan07 = dict(jan15,n='z')
with (HERE / 'selected_signs.tsv').open(encoding='utf-8') as stream:
    rows = list(csv.DictReader(stream,delimiter='\t'))
def read(signs,key):
    return ''.join(' ' if c==' ' else key.get(c,'?') for c in signs)
for row in rows:
    print(row['face'],row['line'],*(read(row['signs'],k) for k in (donor,jan15,jan07)),sep='\t')
names = next(r['signs'] for r in rows if r['face']=='358.4' and r['line']=='1').split()
assert [read(n,jan15) for n in names[2:4]] == ['loren?o','stro?o']
assert [read(n,jan07) for n in names[2:4]] == ['lorenzo','strozo']
assert read('fRAHn7Pd',jan15)=='fran?esi'
assert read('fRAHn7Pd',jan07)=='franzesi'
print('p339 fifth sign of fRAHn7Pd:',read('fRAHn7Pd',jan15),'->',read('fRAHn7Pd',jan07))
