"""Check the first sign copy against the key and audit the conservative reserve count."""
import csv
import json
from pathlib import Path

root=Path(__file__).resolve().parent
def rows(name):
    with (root/name).open() as file:
        return list(csv.DictReader(file,delimiter='\t'))
key=json.loads((root/'key.json').read_text())
lines=[r.split() for r in (root/'transcription.txt').read_text().splitlines()]
second=[r.split() for r in (root/'second_reserve.txt').read_text().splitlines() if not r.startswith('#')]
assert len(lines)==20 and len(second)==8
for line,r in zip(lines,rows('decryption.tsv'),strict=True):
    assert r['groups'].split()==line and ''.join(key.get(c,'?') for c in line)==r['literal']
assert second[3][10]=='70' and lines[15][10]=='30'
second[3][10]='30'  # the independent reviewer settled this sign at higher magnification
def decode(rows):
    return ''.join(key.get(c,'?') for row in rows for c in row)
literal,reviewed=decode(lines[12:]),decode(second)
assert len(literal)==len(reviewed)==242
secure=conditional=letters=0
for r in rows('reserve_words.tsv'):
    a,b=int(r['start_1_based'])-1,int(r['end_inclusive'])
    assert literal[a:b]==r['folded_word']
    same=reviewed[a:b]==r['folded_word']
    assert same==(r['status']=='secure')
    secure+=same
    letters+=(b-a) if same else 0
    conditional+=not same
assert (secure,conditional,letters)==(35,1,165)
controls=json.loads((root/'control_results.json').read_text())
assert controls['refit_seed4101_equals_frozen']
shuffles=controls['shuffle']['runs']
assert len(shuffles)==200 and max(r['heldout_score'] for r in shuffles)<controls['refit_seed4101_heldout_score']
print('35 secure reserve words (165 positions); 36 if line 13 group 11 is 90. None of 200 saved shuffled refits reaches the training-only fit on the reserve.')
