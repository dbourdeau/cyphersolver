"""Align the admitted Spanish word items to the original numerical signs."""
import csv
from collections import Counter
from itertools import groupby
from pathlib import Path
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='transcription.tsv', reading='words.tsv')


def rows(filename):
    with (HERE / filename).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def fold(text):
    text = unicodedata.normalize('NFD', text.lower()).translate(str.maketrans('vjwk', 'uiuc'))
    return ''.join(c for c in text if c.isascii() and c.isalpha())


def aligned():
    keys = {r['sign']: r for r in rows('key.tsv')}
    tx = rows('transcription.tsv')
    starts = {}
    chars = []
    for row in tx:
        label = row['line'] + '.' + row['i']
        if label in starts:
            raise ValueError('Duplicate position ' + label)
        starts[label] = len(chars)
        entry = keys[row['sign']] if row['kind'] == 'sign' else {}
        val = entry.get('value', '?')
        for i, c in enumerate(val):
            chars.append(dict(label=label, sign=row['sign'], kind=row['kind'], char=c, offset=i,
                              eligible=row['doubt']=='0' and entry.get('grade') in ('A','B'),
                              word=None))
    for number, w in enumerate(rows('words.tsv')):
        start = starts[w['first_sign']] + int(w['start_offset'])
        end = starts[w['last_sign']] + int(w['end_offset'])
        part = chars[start:end]
        if (not part or part[0]['label'] != w['first_sign'] or part[-1]['label'] != w['last_sign']
                or part[0]['label'][:3] != part[-1]['label'][:3]
                or not all(c['eligible'] and c['word'] is None for c in part)
                or ''.join(c['char'] for c in part) != fold(w['spanish'])):
            raise ValueError('Unsupported, overlapping or misplaced word: ' + str(w))
        for c in part:
            c['word'] = number
    return chars


def excerpts():
    words = rows('words.tsv')
    chars = aligned()
    for (page, covered), group in groupby(chars, lambda c: (c['label'][:3], c['word'] is not None)):
        part = list(group)
        if covered:
            start, end = part[0], part[-1]
            label = f"{start['label']}:{start['offset']}–{end['label']}:{end['offset']+1}"
            text = ' '.join(words[i]['spanish'] for i, _ in groupby(c['word'] for c in part))
            yield label, text, part


def mechanical():
    for label, _, chars in excerpts():
        units = [(g[0]['sign'], ''.join(c['char'] for c in g))
                 for _, group in groupby(chars, lambda c: c['label']) for g in [list(group)]]
        yield label, [units]


def reading():
    return {r['span']: r['spanish'] for r in rows('decryption.tsv')}


def pairs():
    yield '# model: es-golden-age'
    yield '# source: Manuscript order. Only whole signs covered by admitted words contribute a value. Clear spans, codes and losses break the sequence.'
    last_page = None
    for label, group in groupby(aligned(), lambda c: c['label']):
        chars = list(group)
        row = chars[0]
        if last_page is not None and label[:3] != last_page:
            yield 'PAGE\t?'
        last_page = label[:3]
        if row['kind'] == 'sign':
            value = ''.join(c['char'] for c in chars) if all(c['word'] is not None for c in chars) else '?'
            yield row['sign'] + '\t' + value
        elif row['kind'] == 'code':
            yield row['sign'] + '\t?'
        else:
            yield row['kind'].upper() + '\t?'


def verify():
    found = [(label, text) for label, text, _ in excerpts()]
    edition = rows('decryption.tsv')
    assert found == [(r['span'], r['spanish']) for r in edition]
    for lang, file in [('spanish','reading_es.md'), ('english','translation_en.md')]:
        expected = pages(edition, lang)
        published = (HERE/file).read_text().split('<!-- pages -->\n\n')[1]
        assert expected == published, file
    assert len(rows('words.tsv')) == sum(len(t.split()) for _,t in found) == 421
    assert list(pairs()) == (HERE / 'validation.tsv').read_text().splitlines()
    counts = Counter(r['kind'] for r in rows('transcription.tsv'))
    assert counts == {'sign':2030, 'code':114, 'gap':148, 'clear':343}
    checks = rows('two_page_word_checks.tsv')
    assert len(checks) == 114
    assert sum(int(r['two_page_fit_exact']) for r in checks) == 40
    assert sum(int(r['expanded_fit_exact']) for r in checks) == 99
    independent = rows('independent_keys.tsv')
    reference = {r['sign'].lstrip('.') + ('.' if r['sign'].startswith('.') else ''): (r['extF'], r['grade'])
                 for r in independent if r['extF']}
    key = rows('key.tsv')
    assert reference == {r['sign']:(r['value'],r['grade']) for r in key}
    ordinary = Counter(r['sign'] for r in rows('transcription.tsv') if r['kind']=='sign')
    assert ordinary == {r['sign']:int(r['count']) for r in key}
    for field, count in [('sample_fit',(24,43)),('expanded_fit',(58,63))]:
        common = [r for r in independent if r['series']=='1' and r['extF'] and r[field]]
        assert (sum(r[field]==r['extF'] for r in common),len(common)) == count
    print(f'421 supported items in {len(found)} separated runs; 2,030 ordinary signs and 114 codes. Series agreement 24/43 and 58/63.')


def pages(edition, column):
    result = []
    for page, group in groupby(edition, lambda r:r['span'][:3]):
        result.append('## '+page+'\n\n[…] '+' […] '.join(r[column] for r in group)+' […]')
    return '\n\n'.join(result)+'\n'


if __name__ == '__main__':
    verify()
