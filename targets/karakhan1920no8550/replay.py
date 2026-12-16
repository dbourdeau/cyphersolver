"""Verify both ink passes and the fixed-rank decryption without an optimizer."""
import csv
import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/token-ledger.tsv'}


def text(path):
    return (HERE / path).read_text(encoding='utf-8').strip()


def rows(path):
    return list(csv.DictReader(text('evidence/' + path + '.tsv').splitlines(), delimiter='\t'))


def verify():
    for line in text('evidence/manifest.txt').splitlines():
        digest, name = line.split(maxsplit=1)
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest
    key = json.loads(text('key.json'))
    width = key['width']
    rank = key['wire_block_for_each_plain_column_zero_based']
    assert width == 19 and sorted(rank) == list(range(width))
    order = [i for r in range(width) for i in range(rank.index(r), 250, width)]
    inverse = [order.index(i) for i in range(250)]
    wires = []
    for stem, output in [('fit', 'decryption.txt'), ('cold', 'evidence/cold.projection.txt')]:
        data = text('evidence/' + stem + '.rows')
        assert len(data.splitlines()) == 8 and len(data.split()) == 50
        assert all(len(g) == 5 for g in data.split())
        wire = ''.join(data.split())
        wires.append(wire)
        decoded = ''.join(wire[i] for i in inverse)
        assert decoded == text(output)
        assert ''.join(decoded[i] for i in order) == wire
    a, b = wires
    assert a == text('ciphertext.txt') and (a.count('?'), b.count('?')) == (2, 4)
    changes = {i+1: (order[i]+1, x, y) for i, (x, y) in enumerate(zip(a,b)) if x != y or x == '?'}
    assert len(changes) == 10 and sum('?' not in (x,y) for _,x,y in changes.values()) == 6
    for name in ['comparison', 'ink-disposition']:
        assert changes == {int(r['wire_pos']): (int(r['plain_pos']), r['first'], r['cold']) for r in rows(name)}
    literal = text('decryption.txt')
    spans = rows('token-ledger')
    assert ''.join(x['literal'] for x in spans) == literal
    cursor = 0
    for x in spans:
        assert int(x['start']) == cursor + 1
        cursor += len(x['literal'])
        assert cursor == int(x['end'])
    assert cursor == 250
    assert [sum(x['status'] == s for x in spans) for s in ('exact','open')] == [22,20]
    for stem, count in [('pilot',72), ('expanded',960)]:
        trials = [x.split() for x in text('recovery/'+stem+'.tsv').splitlines()]
        assert len(trials) == count
        best = max((r for r in trials if r[1]=='0'), key=lambda r: float(r[3]))
        assert best[:4] == ['6862','0','19','0.831693']
        assert list(map(int,best[4].split(','))) == rank and best[5] == literal
    shuffles = [r for r in trials if r[1]!='0']
    assert len(shuffles) == 936
    assert max(float(x[3]) for x in shuffles) == 0.646678
    assert max(float(x[3]) for x in shuffles if x[2]=='19') == 0.170434
    return spans, inverse


def mechanical():
    spans, inverse = verify()
    for row in spans:
        if row['status'] != 'marker':
            start = int(row['start'])-1
            yield row['start'], [[(str(inverse[start+i]+1), None if c=='?' else c)
                                   for i,c in enumerate(row['literal'])]]


def reading():
    return {r['start']: r['literal'] if r['status']=='exact' else '#' * len(r['literal'])
            for r in verify()[0] if r['status']!='marker'}


if __name__ == '__main__':
    verify()
    print('Both 250-slot tapes invert. 240 of 246 jointly legible positions agree.')
    print('22 exact spans and 20 open. Both fit winners and expanded shuffle bounds checked.')
