"""Rebuild the gloss table, replay every field and measure the two marked texts."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DOCS = {'61-II': 'validation.tsv', '109': '109-validation.tsv'}
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription=', '.join(d+'.txt' for d in DOCS),
               reading=', '.join(d+'-ru.md' for d in DOCS))
# As in trud1920 via kwadrat1921, adapt Russian to the ASCII replay.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split(),
                 strict=True))


def text(name):
    return (HERE/name).read_text(encoding='utf-8')


def rows(name):
    for line in text(name).splitlines():
        if line and not line.startswith('#'):
            yield line.split()


def votes(name):
    for loc, *pairs, eq, letters in rows(name):
        assert eq == '=' and loc.startswith('3.90.') == (name == 'control.txt')
        for pair, letter in zip(pairs, letters, strict=True):
            if letter != '?' and pair.isdigit():
                yield pair, letter


def rebuild():
    counts = defaultdict(Counter)
    for pair, letter in votes('gloss.txt'):
        counts[pair][letter] += 1
    yield 'token\tvalue\tgrade\tobservations'
    for p, c in sorted(counts.items()):
        letter, n = c.most_common(1)[0]
        # The two tentative ф marks belong to the separator 14 20.
        value = letter if p != '14' and n >= 2 and n*2 > sum(c.values()) else '?'
        detail = ','.join(f'{v}={k}' for v, k in c.most_common())
        yield '\t'.join((p, value, 'C' if value != '?' else '-', detail))


def key():
    return {p: v for p, v, *_ in list(rows('key.tsv'))[1:] if v != '?'}


def groups(doc):
    parts = [[]]
    refs = []
    for line in text(doc+'.txt').splitlines():
        if line.startswith('# nr ') and line.endswith('/op'):
            refs.append(line[2:])
            parts.append([])
        elif line and not line.startswith('#'):
            parts[-1].extend(line.split())
    assert refs == (['nr 141/op', 'nr 101/op'] if doc == '109' else [])
    assert list(map(len, parts)) == {'61-I':[186], '61-II':[100], '109':[11,25,12]}[doc]
    assert all(re.fullmatch('[0-9?]{5}', g) for part in parts for g in part)
    return parts


def units(doc, variant=None):
    """Yield source field, pair, literal value and function. No pairing across clear matter."""
    k = key()
    field = 0
    for seg, part in enumerate(groups(doc)):
        if seg:
            yield field, ('141/op', '101/op')[seg-1], None, 'clear'
        if variant and doc == '109' and seg == 1:
            assert part[23] == '52274'
            part[23] = variant
        digits = ''.join(part)
        ps = [digits[i:i+2] for i in range(0, len(digits), 2)]
        stops = {j for i in range(len(ps)-1) if ps[i:i+2] == ['14','20'] for j in (i,i+1)}
        for i, p in enumerate(ps):
            role = 'text'
            if i in stops:
                role = 'separator'
            elif len(p) == 1:
                assert p == '0'
                role = 'single'
            elif doc == '61-II' and i >= len(ps)-2:
                assert ps[-2:] == ['?4','20']
                role = 'end?'
            yield field + 1 + 2*i//5, p, k.get(p) if role in ('text','end?') else None, role
        field += len(part)


def raw(doc):
    by_field = defaultdict(list)
    for f, p, v, role in units(doc):
        by_field[f].append((p, v or '·', role))
    yield '# Pairs belong to the field where they start. · = unresolved or break. See the transcription for service text.'
    yield '# field\tgroup\tpairs\toutput\tbreaks'
    for i, g in enumerate((g for part in groups(doc) for g in part), 1):
        ps, vs, roles = zip(*by_field[i])
        marks = [f'{p}={role}' for p, role in zip(ps,roles) if role != 'text']
        yield '\t'.join([str(i), g, ' '.join(ps), ''.join(vs), ' '.join(marks) or '-'])


def validation(doc, variant=None, nofig=False, body=False):
    stream = list(units(doc, variant))
    if body:
        stream = stream[:next(i for i,u in enumerate(stream) if u[1] == '101/op')]
    ps = [u[1] for u in stream]
    mask = set()
    if nofig:
        for seq in (['66 82 66 23','66 20'] if doc == '61-II' else ['66 33 66 39']):
            pat = seq.split()
            start, = [i for i in range(len(ps)) if ps[i:i+len(pat)] == pat]
            mask.update(range(start, start+len(pat)))
    yield '# source: '+doc+'.txt and key.tsv. Use validate_ru.py for Russian.'
    for i, (_, p, v, role) in enumerate(stream):
        yield p+'\t'+('?' if i in mask or (nofig and role == 'end?') else v or '?')


def files(build=False):
    def check(name, lines):
        data = '\n'.join(lines)+'\n'
        if build:
            (HERE/name).write_text(data, encoding='utf-8')
        assert text(name) == data, name
    check('key.tsv', rebuild())
    k = key()
    control = list(votes('control.txt'))
    score = sum(k.get(p) == v for p,v in control)
    print('Letter values, control matches, total', len(k), score, len(control))
    assert (len(k),score,len(control)) == (25,42,47)
    for doc in ['61-I', *DOCS]:
        check(doc+'-raw.tsv', raw(doc))
        if doc in DOCS:
            check(DOCS[doc], validation(doc))
    def plain(doc):
        return ''.join(v or '·' for _,_,v,_ in units(doc))
    join = plain('61-I')[-5:] + plain('61-II')[:6]
    assert join == 'направления'
    print('Across the forms', join)


def segments():
    for doc in DOCS:
        reading_file = text(doc+'-ru.md')
        chunks = re.findall('⟦(.*?)⟧', reading_file)
        words = [w.strip('.,!?—') for chunk in chunks for w in chunk.split() if w != "—"]
        if doc == '109':
            assert [len(c.split()) for c in chunks] == [4,12,4]
            assert re.findall(r'\bnr [0-9]+/op', reading_file) == ['nr 141/op','nr 101/op']
        stream = [(p,v) for _,p,v,r in units(doc) if r == 'text']
        pos = 0
        for i, ((raw_word, edited), word) in enumerate(zip(rows(doc+'-words.tsv'),words,strict=True),1):
            span = stream[pos:pos+len(raw_word)]
            assert raw_word == ''.join(v or '·' for _,v in span), (doc,i,raw_word,span)
            assert edited == word, (doc,i,edited,word)
            if '[' not in word:
                assert raw_word.isalpha() and raw_word == word.lower(), (doc,i,word)
            pos += len(raw_word)
            yield doc, i, span, word
        assert pos == len(stream), (doc,pos,len(stream))


def mechanical():
    for doc, i, span, _ in segments():
        yield f'{doc}.{i}', [[(p,LATIN.get(v)) for p,v in span]]


def reading():
    return {f'{doc}.{i}': ''.join(LATIN.get(c,c) for c in word.lower())
            for doc,i,_,word in segments()}


def measure(doc):
    words = [w for d,_,_,w in segments() if doc == d]
    sure = [w for w in words if '[' not in w]
    print(doc, len(sure), '/', len(words), *sure)
    return dict(cipher_words=len(words), holes=len(words)-len(sure), read_share=round(len(sure)/len(words),6))


if __name__ == '__main__':
    files('--build' in sys.argv)
    if '--build' not in sys.argv:
        prof = json.loads(text('profile.json'))
        out = prof['outcome']
        total = holes = 0
        for d, t in zip(prof['documents'],out['texts'],strict=True):
            doc = d['id']
            gs = [g for part in groups(doc) for g in part]
            assert d['length']['tokens'] == len(gs) and d['length']['distinct'] == len(set(gs))
            assert t['doc'] == doc and t.items() >= measure(doc).items()
            total += t['cipher_words']
            holes += t['holes']
        assert out['fraction_read'] == round(1-holes/total,6)
        for digest, name in rows('SHA256SUMS.txt'):
            assert sha256(text(name).encode('utf-8')).hexdigest() == digest, name
        print('Whole texts',total-holes,'/',total,'and manifest verified.')
