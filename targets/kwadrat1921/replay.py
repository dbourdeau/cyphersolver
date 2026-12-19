"""Rebuild the gloss table, verify all witness columns and compare the Russian reading.
python replay.py --build regenerates key, decryptions and validation input.
python replay.py checks them, the word boundaries, the counts and the hashes.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DOCS = ('681',)
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='681.txt', reading='681-ru.md')
# The extra cells transcribed from I.301.8.664/3 p. 53. # is liczba, digit unknown.
GRID = dict(zip('16 18 19 32 43 52 74'.split(), 'вьцю#лх'))


def text(file):
    return (HERE/file).read_text(encoding='utf-8')


def rows(file):
    for line in text(file).splitlines():
        if line and not line.startswith('#'):
            yield line.split()


def pairs(group):
    if len(group) != 6:
        return ('??', '??')
    def diff(x, y):
        return '?' if '?' in (x, y) else str((int(x)-int(y)) % 10)
    a,b,c,d,e,f = group
    return (diff(b,a)+diff(c,f), diff(d,a)+diff(e,f))


def gloss(file):
    for strip,*items in rows(file):
        for i,item in enumerate(items, 1):
            group, values = item.split(':')
            assert len(values) == 2 and len(group) == 6
            for side,(pair,value) in enumerate(zip(pairs(group), values), 1):
                if '?' not in pair and value not in '?-':
                    yield pair, value, f'{strip}.{i}/{side}'


def rebuild():
    votes = defaultdict(Counter)
    for pair,value,_ in gloss('gloss.txt'):
        votes[pair][value] += 1
    key = {}
    for pair,counts in votes.items():
        v,n = counts.most_common(1)[0]
        if n >= 2 and n*2 > sum(counts.values()):
            key[pair] = v
    assert key['19'] == 'н' and votes['19'] == {'н':2}
    key.update(GRID)
    yield 'token\tvalue\tgrade\tobserved_votes\tsource'
    for pair,v in sorted(key.items()):
        counts = ','.join(f'{x}={n}' for x,n in votes[pair].most_common()) or '-'
        src = 'H\t'+counts+'\t664/3 p.53' if pair in GRID else 'C\t'+counts+'\t664/4 gloss.txt'
        yield f'{pair}\t{v}\t{src}'


def readkey():
    return {p:v for p,v,*rest in list(rows('key.tsv'))[1:]}


def columns(doc):
    entries = list(rows(doc+'.txt'))
    assert len(entries) == 118
    for i, (pos,selected,base,other,*last) in enumerate(entries,1):
        assert int(pos) == i
        assert all(x=='-' or re.fullmatch('[0-9?]{5,6}',x) for x in (base,other,*last))
        assert len(last) == 1
        assert (last[0]=='-') == (85<=i<=114)
        # Majority, preferring the typescript for the two ties in the short copy's gap.
        assert selected == (base if base==last[0] else other), (i,selected,base,other,last)
    return entries


def units(doc):
    key = readkey()
    for line in text(doc+'.txt').splitlines():
        if line.startswith('# 72 '):
            for group in line.split()[2:]:
                yield 'addr-'+group, None
    for _,g,*_ in columns(doc):
        for p in pairs(g):
            yield p,key.get(p)


def decrypt(doc):
    key = readkey()
    yield '# Each row has the edited group, both pairs and their raw values, then the raw values of each witness in transcription order.'
    yield '# Address groups use a different code. Middle dot = open. # = number sign. A dash means the copy has no group here.'
    for line in text(doc+'.txt').splitlines():
        if line.startswith('# pos '):
            yield '# pos\tgroup\tpair1\tpair2\traw\t72+73\t86+85\t70+71'
        elif line.startswith('# '):
            yield line
            if line.startswith(('# 72 ', '# 86 ', '# 70 ')):
                yield '# address output: '+' '.join('·' for _ in line.split()[2:])
        elif line:
            pos,g,*witnesses = line.split()
            def raw(x):
                return '-' if x=='-' else ''.join(key.get(p,'·') for p in pairs(x))
            yield '\t'.join([pos,g,*pairs(g),raw(g),*map(raw,witnesses)])


def validation(docs=DOCS):
    yield '# source: 681.txt and key.tsv. Run validate_ru.py for the Russian model.'
    yield '# note: All fields. Only letters enter the language score. Each nonletter breaks the stream.'
    for doc in docs:
        yield '# '+doc
        for p,c in units(doc):
            yield p+'\t'+(c if c and c.isalpha() else '?')


def table(lines):
    return '\n'.join(lines)+'\n'


def files(build=False):
    def compare(file,lines):
        s = table(lines)
        if build:
            (HERE/file).write_text(s, encoding='utf-8')
        assert text(file)==s, file
    compare('key.tsv',rebuild())
    for doc in DOCS:
        compare(doc+'-raw.tsv', decrypt(doc))
    compare('validation.tsv',validation())
    key = readkey()
    control = list(gloss('control.txt'))
    print('Table, control correct, emitted, total:',len(key),sum(key.get(p)==v for p,v,_ in control),
          sum(p in key for p,v,_ in control),len(control))



# docs/_replay.py compares ASCII letters. Use the reversible letter escapes
# of trud1920, extending them for numerals. Unvalued pairs remain gaps.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))
LATIN.update(dict(zip('0123456789', 'qz qx qy qf qg qh ql qm qn qo'.split())))


def segments():
    address,body = re.findall('⟦(.*?)⟧',text('681-ru.md'))
    assert address == '[… 16]'
    stream = list(units('681'))
    assert sum(p.startswith('addr-') for p,c in stream) == 16
    groups = [p[5:] for p,_ in stream[:16]] + [row[1] for row in columns('681')]
    assert len(groups) == 134 and len(set(groups)) == 124
    assert len(set(p for p,_ in stream[16:])) == 40
    yield 'address', stream[:16], ['[…]']*16
    words = [word.strip('.,') for word in body.split()]
    pos = 16
    for i,((raw,edited),word) in enumerate(zip(rows('words.tsv'),words,strict=True),1):
        assert word == edited, (word,edited)
        span = stream[pos:pos+len(raw)]
        assert raw == ''.join(c or '·' for _,c in span), (i,raw,span)
        if '[' not in word:
            assert raw == word.lower() and raw.isalpha()
        pos += len(raw)
        yield f'681.{i}',span,[word]
    assert pos == len(stream)


def mechanical():
    for label,span,_ in segments():
        yield label,[[(p,LATIN.get(v)) for p,v in span]]


def reading():
    def ascii_word(w):
        return ''.join(LATIN.get(c,c) for c in w.lower()).replace('[?]', '[#]')
    return {label:' '.join(map(ascii_word,words)) for label,_,words in segments()}


def measure():
    words = [w for _,_,words in segments() for w in words]
    n = len(words)
    holes = sum('[' in w for w in words)
    return dict(cipher_words=n, holes=holes, read_share=round((n-holes)/n,6))


if __name__ == '__main__':
    files('--build' in sys.argv)
    counts = measure()
    print(counts)
    if '--build' not in sys.argv:
        outcome = json.loads(text('profile.json'))['outcome']
        assert outcome['fraction_read'] == counts['read_share']
        assert outcome['texts'][0].items() >= counts.items()
        for digest,filename in rows('SHA256SUMS.txt'):
            assert sha256(text(filename).encode('utf-8')).hexdigest() == digest, filename
        print('Profile counts and manifest agree.')
