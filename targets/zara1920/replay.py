"""Apply both sealed keys to the entire tape. Check word boundaries and count strict words."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading.md')
DIVIDED = False
POLYPHONY = {}
# Same escapes as trud1920 and kwadrat1921 for the ASCII alignment in docs/_replay.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split(),
                 strict=True))


def text(name):
    return (HERE/name).read_text(encoding='utf-8')


seal = json.loads(text('key.json'))
AUTO, KEY = seal['key_auto_sa'], seal['key_train_curated']


def strips(collated=False):
    rows = [s.split() for s in text('transcription.txt').splitlines() if s.startswith('9589_s')]
    assert [r[0] for r in rows] == [f'9589_s{i:02}' for i in range(1,28)]
    rows = [r[1:] for r in rows]
    if collated:
        for line in text('transcription.txt').splitlines():
            if line.startswith('# scan '):
                _, _, loc, old, new = line.split()
                i, j = map(int, loc[1:].split('.'))
                assert rows[i-1][j-1] == old
                rows[i-1][j-1] = new
    assert rows[2][-1] == '73734' and rows[3][0] == '4'
    rows[2][-1] += rows[3].pop(0)
    return rows


def units(collated=False):
    for i, row in enumerate(strips(collated), 1):
        for j, g in enumerate(row, 1):
            # S23 retains ?88 as a gap, but its second triplet 244 is legible.
            split = len(g) == 6 and (g.isdigit() or (collated and g == '?88244'))
            parts = [g[:3],g[3:]] if split else [g]
            for h in parts:
                code = h[:2] if split and h.isdigit() and h != '000' else '?'
                yield i, j, h, code


def pairs(key, start=1, collated=False):
    return ''.join(f"{p}\t{key.get(p, '?')}\n" for i,j,h,p in units(collated) if i >= start)


def table():
    yield 'strip\tfield\ttriplet_or_break\tprefix\tautomatic\tcurated'
    for i, j, h, p in units(collated=True):
        yield f"S{i:02}\t{j}\t{h}\t{p}\t{AUTO.get(p, '·')}\t{KEY.get(p, '·')}"


def segments():
    chunks = re.findall('⟦(.*?)⟧', text('reading.md'))
    words = [w.strip('.,!?«»') for chunk in chunks for w in chunk.split()]
    stream = list(units(collated=True))
    pos = n = 0
    for row in text('words.tsv').splitlines()[1:]:
        raw, reading = row.split('\t')
        length = 0 if raw == '-' else len(raw)
        span = stream[pos:pos+length]
        pos += length
        assert ''.join(KEY.get(p,'·') for i,j,h,p in span) == raw.replace('-',''), row
        if reading == '/':
            assert all(h == '000' or h in ('[dwe_tocki]','[zpt]','[toek]') for i,j,h,p in span)
            continue
        assert words[n] == reading, (n, words[n], reading)
        if '[' not in reading:
            assert raw.isalpha() and raw == reading.lower(), row
        n += 1
        yield n, span, reading
    assert pos == len(stream) and n == len(words)


def mechanical():
    for n, span, word in segments():
        yield str(n), [[(p, LATIN.get(KEY.get(p))) for i,j,h,p in span]]


def reading():
    return {str(n): ''.join(LATIN.get(c,c) for c in w.lower()) for n, span, w in segments()}


def files(build=False):
    key_table = 'token\tvalue\tautomatic\ttraining_count\n'
    freq = Counter(p for i,j,h,p in units() if i <= 18)
    key_table += ''.join(f'{p}\t{v}\t{AUTO[p]}\t{freq[p]}\n' for p,v in sorted(KEY.items()))
    for path, data in [('key.tsv',key_table), ('decryption.tsv','\n'.join(table())+'\n'), ('validation.tsv',pairs(KEY, collated=True))]:
        if build:
            (HERE/path).write_text(data, encoding='utf-8')
        assert text(path) == data
    assert sha256(text('key.json').encode()).hexdigest() == 'b78171d2967ba4734e1c067214dfb20bdf3246a24f1e674a0277802786a5f1ca'
    assert AUTO | seal['train_only_edits'] == KEY
    train, test = [Counter(p for i,j,h,p in units() if (i > 18) == side and p != '?')
                   for side in (False,True)]
    assert train.keys() == KEY.keys() == AUTO.keys() and len(train) == 48
    assert sum(train.values()) == 304 and sum(test.values()) == 155
    assert (test - Counter({p:test[p] for p in KEY})) == {'81':1,'18':1,'35':1}
    print('Prefixes per letter', Counter(KEY.values()))
    print('Fields by split', [sum(g[0] != '[' for r in block for g in r)
                              for block in (strips()[:18], strips()[18:])])
    # Score the later collation separately from the original prediction.
    for side in [False,True]:
        rows = [(s,w) for n,s,w in segments() if bool(s and s[0][0] > 18) == side]
        sure = [(s,w) for s,w in rows if '[' not in w]
        auto = [w for s,w in sure if ''.join(AUTO.get(p,'·') for _,_,_,p in s) == w.lower()]
        print('Collated S19–27' if side else 'Collated S01–18', len(sure), '/', len(rows), *[w for s,w in sure])
        print('Also automatic', *auto)
        assert (len(sure),len(rows),len(auto)) == ((10,25,7) if side else (34,52,26))
    for word, digits in [('ограничив', '197 219 323 145 515 877 744 877 166'),
                         ('для', '904 484 314')]:
        span, = [s for n,s,w in segments() if w == word]
        assert [h for i,j,h,p in span] == digits.split()
        assert ''.join(AUTO[p] for i,j,h,p in span) == word
    span, = [s for n,s,w in segments() if w == 'ПРУВСК']
    assert [h for i,j,h,p in span] == '655 323 307 586 867 686'.split()
    assert ''.join(AUTO[p] for i,j,h,p in span) == 'прувск'


if __name__ == '__main__':
    files('--build' in sys.argv)
    if '--build' not in sys.argv:
        prof = json.loads(text('profile.json'))
        out = prof['outcome']
        doc, = out['texts']
        groups = [g for row in strips(collated=True) for g in row if not g.startswith('[')]
        length = prof['documents'][0]['length']
        assert (len(groups),len(set(groups))) == (length['tokens'],length['distinct'])
        assert (doc['cipher_words'],doc['holes'],doc['read_share']) == (77,33,round(44/77,6))
        assert out['fraction_read'] == doc['read_share']
        for row in text('SHA256SUMS.txt').splitlines():
            digest, name = row.split()
            data = (HERE/name).read_bytes() if name.endswith('.gz') else text(name).encode()
            assert sha256(data).hexdigest() == digest, name
        print('Word counts and manifest verified.')
