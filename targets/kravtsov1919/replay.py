"""Check the unedited decryption, the complete word division and the measured shares."""
from collections import Counter
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DOCS = ('A', 'B')
SOURCES = dict(key='key.tsv', transcription=', '.join(d+'.txt' for d in DOCS),
               reading=', '.join(d+'-ru.md' for d in DOCS))
DIVIDED = False
POLYPHONY = {}


def text(name):
    return (HERE / name).read_text(encoding='utf-8')


def rows(name):
    for line in text(name).splitlines():
        if line and not line.startswith('#'):
            yield line.split()


def lines(doc):
    key = {t: v for t, v, grade in list(rows('key.tsv'))[1:]}
    assert len(key) == 29
    for label, *symbols in rows(doc+'.txt'):
        parts = []
        for mark in symbols:
            if mark in ('[del]', '[≡]', '-', ',', '/', '.'):
                continue
            token = mark.lstrip('^').rstrip('?').rstrip('.')
            assert re.fullmatch(r'[0-9]{2}|\[2…?\]', token)
            parts.append((token, key.get(token)))
        yield label, symbols, parts


def units(doc):
    return [pair for _, _, parts in lines(doc) for pair in parts]


def literal(parts):
    return ''.join(v or '·' for _, v in parts)


def raw(doc):
    yield '# image.line\ttranscription\tkey output (· = no value)'
    for line, symbols, parts in lines(doc):
        yield '\t'.join([line, ' '.join(symbols), literal(parts)])


def validation():
    yield '# source: Complete transcription in page order, direct lookup in key.tsv.'
    yield '# note: Unknown signs and document breaks split the run. Only letters enter the language model.'
    for i, doc in enumerate(DOCS):
        if i:
            yield 'break\t?'
        for token, v in units(doc):
            value = v or '?'
            yield token+'\t'+value


def files(build=False):
    outputs = [(doc+'-raw.tsv', raw(doc)) for doc in DOCS]
    outputs.append(('validation.tsv', validation()))
    for pages in ({10, 11, 12, 13, 14}, {15, 16}):
        support = Counter(t for d in DOCS for line, _, pairs in lines(d)
                          if int(line.split('.')[0]) in pages for t, v in pairs if v)
        assert len(support) == 29
        print(sorted(pages), sum(support.values()), 'assigned positions, all 29 values used')
    for name, data in outputs:
        body = '\n'.join(data)+'\n'
        if build:
            (HERE / name).write_text(body, encoding='utf-8')
        assert text(name) == body, name


# Cyrillic escapes from trud1920 via kwadrat1921. The shared checker folds ASCII.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))



def encode(s):
    return ''.join(LATIN.get(c, c) for c in s.lower())


def segments(doc):
    stream = units(doc)
    pos = 0
    chunks = re.findall(r'⟦(.*?)⟧', text(doc+'-ru.md'))
    # Follow the count sheet. Initial and surname are a single name.
    body = ' '.join(chunks).replace('Ф. Латышов', 'Ф.Латышов')
    words = [w.strip('.,!?:') for w in body.split() if w != '—']
    for i, ((raw_word, grade), word) in enumerate(zip(rows(doc+'-words.tsv'), words, strict=True), 1):
        start = pos
        pos += len(raw_word)
        assert literal(stream[start:pos]) == raw_word, (doc, i, raw_word, stream[start:pos])
        assert grade in ('E', 'O', 'N', 'R', 'U')
        if grade in ('E', 'O', 'N'):
            assert raw_word.strip('.,') == word.lower().replace('.', ''), (doc, i, raw_word, word)
        else:
            assert '[' in word and ']' in word, (doc, i, word)
            if grade == 'U':
                assert word == '[…]'
        yield f'{doc}.{i}', stream[start:pos], word, grade
    assert pos == len(stream), stream[pos:]


def mechanical():
    for doc in DOCS:
        for label, span, word, grade in segments(doc):
            yield label, [[(p, encode(v) if v else None) for p, v in span]]


def reading():
    # Exact output under a disputed alternative is still uncertain.
    # Brackets alone around the same letters do not tell the shared checker.
    def shown(span, word, grade):
        if grade == 'R' and literal(span) == word.lower().strip('[?]'):
            return '#' * len(encode(literal(span)))
        return encode(word)
    return {label: shown(span, word, grade) for doc in DOCS
            for label, span, word, grade in segments(doc)}


def measure(doc):
    classes = Counter(grade for _, _, _, grade in segments(doc))
    n = sum(classes.values())
    holes = classes['R'] + classes['U']
    print(doc, len(units(doc)), 'positions', len(set(p for p, _ in units(doc))), 'types', classes)
    return dict(cipher_words=n, holes=holes, read_share=round(1-holes/n, 6))


if __name__ == '__main__':
    files('--build' in sys.argv)
    if '--build' not in sys.argv:
        outcome = json.loads(text('profile.json'))['outcome']
        total = missing = 0
        assert [e['doc'] for e in outcome['texts']] == list(DOCS)
        for entry in outcome['texts']:
            counts = measure(entry['doc'])
            assert all(entry[k] == v for k, v in counts.items())
            total += counts['cipher_words']
            missing += counts['holes']
        assert outcome['fraction_read'] == round(1-missing/total, 6)
        print(total-missing, 'of', total, 'read')
