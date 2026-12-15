"""Rebuild each column and audit every numbered slot against the two transcripts."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key':'key.json', 'transcription':'transcription.txt', 'reading':'words.tsv'}
def read(name):
    return (HERE/name).read_text(encoding='utf-8')

KEY = json.loads(read('key.json'))
ORDER = KEY['send_to_plain']
W = len(ORDER)
CUT = W * (KEY['train_rows'][1]+1)


def tape(name):
    lines = [l.split() for l in read(name).splitlines() if l and not l.startswith('#')]
    assert lines[4][-1] == lines[5][0] == 'ovvit'
    g = [v for line in lines for v in line if v!='/']
    assert g[45:47]==['ovvit','ovvit']
    del g[46]
    assert len(g)==87 and g[11]=='lg' and g[28:31]==['etny','lub','tnsyr'] and g[34:36]==['vg','lg']
    g[34:36]=['?']
    g[28:31]=['?']
    del g[11]
    assert g[40:42]==['aukvi','ovvit']
    g.insert(40,'?')
    s = ''.join(v if len(v)==5 else '?????' for v in g)
    assert len(s)==420 and s.count('?')==35
    return s


def decode(name):
    wire = tape(name)
    assert sorted(ORDER) == list(range(W))
    route = [i for c in ORDER for i in range(c, len(wire), W)]
    inverse = sorted(range(len(wire)), key=route.__getitem__)
    plain = ''.join(wire[i] for i in inverse)
    assert ''.join(plain[c::W] for c in ORDER) == wire
    if name == 'original.txt':
        assert plain[:CUT] == ''.join(KEY.get('literal', KEY.get('training_literal')))
    return plain, inverse


def table():
    old, ix = decode('original.txt')
    new, ix2 = decode('transcription.txt')
    assert ix == ix2
    lines = ['row0\tset\toriginal\tscan']
    for i in range(0,len(old),W):
        lines.append(f"{i//W}\t{'fit' if i<CUT else 'reserve'}\t{old[i:i+W]}\t{new[i:i+W]}")
    return '\n'.join(lines)+'\n'


def slots():
    old, ix = decode('original.txt')
    new, _ = decode('transcription.txt')
    assert table() == read('decryption.tsv')
    cursor = 0
    rows = list(csv.DictReader(read('words.tsv').splitlines(),delimiter='\t'))
    for row in rows:
        a,b = int(row['start0']),int(row['end_excl'])
        assert a == cursor < b
        assert row['original'] == old[a:b] and row['scan'] == new[a:b]
        cursor = b
        if row['literal'] == 'yes':
            assert row['latin'] == new[a:b].strip('x') and '?' not in row['latin']
        else:
            assert row['latin'] == '[…]' or row['latin'].startswith('[') and row['latin'].endswith(']')
    assert cursor == len(new)
    return rows


def mechanical():
    plain, indices = decode('transcription.txt')
    result = []
    for row in slots():
        a,b = int(row['start0']), int(row['end_excl'])
        # Remove only the boundary signs shown in the ledger, never interior letters.
        while a<b and plain[a]=='x': a+=1
        while b>a and plain[b-1]=='x': b-=1
        units = [(str(indices[i]), None if plain[i]=='?' else plain[i]) for i in range(a,b)]
        result.append((row['start0'], [units]))
    return result


def reading():
    return {r['start0']: r['latin'] if r['latin']!='[…]' else '#'*len(r['scan'].strip('x')) for r in slots()}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    for line in read('SHA256SUMS.txt').splitlines():
        digest, name = line.split('  ')
        assert hashlib.sha256((HERE/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==digest, name
    profile = json.loads(read('profile.json'))['outcome']
    entry = profile['texts'][0]
    words = slots()
    exact = sum(r['literal']=='yes' for r in words)
    assert entry['cipher_words'] == len(words) and entry['holes'] == len(words)-exact
    assert abs(exact/len(words)-profile['fraction_read']) < 1e-7
    assert profile['fraction_read'] == entry['read_share']
    print('Both tapes invert exactly.',len(tape('original.txt')),'slots.',exact,'of',len(words),'literal.')
    print('Reserve literals:', ' '.join(r['latin'] for r in words if r['literal']=='yes' and int(r['start0'])>=CUT))
