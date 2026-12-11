"""Replay the three Hong wires, the independent Berlin wire-group control and the Paris collation."""
import csv
import random
from pathlib import Path

root = Path(__file__).resolve().parent
def rows(path):
    with path.open() as file:
        return list(csv.DictReader((line for line in file if not line.startswith('#')), delimiter='\t'))
def reblock(wire):
    digits = ''.join(wire)
    assert len(digits) % 4 == 0
    return [digits[i:i+4] for i in range(0, len(digits), 4)]

key = {r['code']:r['value'] for r in rows(root/'key.tsv')}
assert len(key) == 218
for id, expected in [('7143',(45,90)),('7156',(8,34)),('7157',(25,71))]:
    p = root/id
    physical = rows(p/'transcription.tsv')
    if id == '7143':
        assert [g for r in physical if r['section']=='marker' for g in r['groups'].split()] == ['3163']
        groups = [g for r in physical if r['section']=='body' for g in r['groups'].split()]
    else:
        wire = [g for r in physical for g in r['groups'].split()]
        groups = reblock(wire)
        if id == '7156':
            a = [r['groups'].split() for r in rows(p/'first_transcription.tsv')]
            b = [[r[c] for c in 'ABCD'] for r in rows(root/'berlin_second.tsv')]
            consensus = [''.join(x if x == y else '?' for x,y in zip(g,h,strict=True))
                         for ar,br in zip(a,b,strict=True) for g,h in zip(ar,br,strict=True)]
            assert consensus == wire and groups.pop(0) == '3163'
            rng = random.Random(19090201 + 7156)
            scores = []
            for _ in range(1999):
                shuffled = reblock(rng.sample(wire,len(wire)))[1:]
                scores.append(sum(g in key for g in shuffled))
            assert max(scores) < 8
            print(f'Berlin: no shuffle reaches 8 of 34 in 1999 trials; maximum {max(scores)}.')
    text = ''.join(key.get(g,'□') for g in groups)
    count = sum(g in key for g in groups)
    assert (count,len(groups)) == expected and text == (p/'reading_zh.md').read_text().strip()
    saved = rows(p/'decryption.tsv')
    assert [(r['group'],r['strict']) for r in saved] == list(zip(groups,text,strict=True))
    print(f'{id}: {count}/{len(groups)} strict.')
    if id == '7157':
        quote=(root/'paris_quotation.txt').read_text().strip()
        comparisons=[(i,c,q) for i,(c,q) in enumerate(zip(text,quote),1) if c!='□']
        assert len(quote)==67 and len(comparisons)==24
        assert [(i,c,q) for i,c,q in comparisons if c!=q]==[(18,'止','比'),(49,'因','情')]
        print('Paris: 22/24 strict characters agree with the 67-character quotation at offset zero.')
