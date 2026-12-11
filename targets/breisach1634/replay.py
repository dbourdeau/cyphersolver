"""Align the admitted Spanish word items to the original numerical signs."""
import csv
from collections import Counter
from itertools import groupby
from pathlib import Path
import re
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
    """The whole cipher text with the whole key (every ordinary sign, grades A, B and C, doubtful figures under
    their transcribed label). Codes, losses, clear spans and page ends break the sequence."""
    keys = {r['sign']: r['value'] for r in rows('key.tsv')}
    yield '# model: es-golden-age'
    yield '# source: transcription.tsv, whole cipher text; every ordinary sign takes its key.tsv value (grades A, B and C). Codes, losses and clear spans break the sequence.'
    last_page = None
    for row in rows('transcription.tsv'):
        if last_page is not None and row['line'][:3] != last_page:
            yield 'PAGE\t?'
        last_page = row['line'][:3]
        if row['kind'] == 'sign':
            yield row['sign'] + '\t' + keys[row['sign']]
        elif row['kind'] == 'code':
            yield row['sign'] + '\t?'
        else:
            yield row['kind'].upper() + '\t?'


def word_pairs():
    """Superseded test input: only the signs inside the 421 chosen words carry a value."""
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
        published = (HERE/file).read_text().split('<!-- pages -->\n\n')[1]
        if lang == 'spanish':
            assert full_pages() == published, file
        else:  # the English is a translation: same pages, a hole wherever the Spanish has one
            es = full_pages()
            heads = lambda t: re.findall(r'^## (\d+)$', t, re.M)
            holes = lambda t: [p.count('[…]') for p in re.split(r'^## \d+$', t, flags=re.M)]
            assert heads(published) == heads(es) and holes(published) == holes(es), file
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
    context = run_context()
    assert context == {'both': 30, 'one': 126, 'none': 85}
    gaps = gap_counts()
    assert gaps == {'in_words': 883, 'ab_outside': 1016, 'ab_runs': 306, 'c_outside': 112, 'doubtful_outside': 19,
                    'codes': 114, 'distinct_codes': 57, 'losses': 148}
    print(f'421 supported items in {len(found)} separated runs; 2,030 ordinary signs and 114 codes. Series agreement 24/43 and 58/63.')
    print(f"Runs with clear text on both sides {context['both']}, on one side {context['one']}, on neither {context['none']}.")
    print(f"Signs outside the words: {gaps['ab_outside']} of grade A or B in {gaps['ab_runs']} runs, {gaps['c_outside']} of "
          f"grade C, {gaps['doubtful_outside']} doubtful; {gaps['codes']} codes ({gaps['distinct_codes']} groups), "
          f"{gaps['losses']} losses. Tokens in words: {gaps['in_words']} of 2,144.")


def run_context():
    """How many runs of supported words have clear Spanish directly before and after them on the same page."""
    tx = rows('transcription.tsv')
    keys = {r['sign']: r for r in rows('key.tsv')}
    index = {r['line'] + '.' + r['i']: n for n, r in enumerate(tx)}
    out = Counter()
    for _, _, part in excerpts():
        a, b = index[part[0]['label']], index[part[-1]['label']]
        before = tx[a - 1] if a and tx[a - 1]['line'][:3] == tx[a]['line'][:3] else None
        after = tx[b + 1] if b + 1 < len(tx) and tx[b + 1]['line'][:3] == tx[b]['line'][:3] else None
        left = before is not None and before['kind'] == 'clear' and part[0]['offset'] == 0
        right = (after is not None and after['kind'] == 'clear'
                 and part[-1]['offset'] == len(keys[tx[b]['sign']]['value']) - 1)
        out[('none', 'one', 'both')[left + right]] += 1
    return dict(out)


def gap_counts():
    """What lies outside the supported words: ordinary signs by grade and doubt, codes and losses."""
    tx = rows('transcription.tsv')
    keys = {r['sign']: r for r in rows('key.tsv')}
    inside = {c['label'] for c in aligned() if c['word'] is not None}
    out = Counter(codes=0, losses=0, in_words=0, ab_outside=0, ab_runs=0, c_outside=0, doubtful_outside=0)
    previous = False
    for r in tx:
        label = r['line'] + '.' + r['i']
        ab = False
        if r['kind'] == 'code':
            out['codes'] += 1
        elif r['kind'] == 'gap':
            out['losses'] += 1
        elif r['kind'] == 'sign':
            if label in inside:
                out['in_words'] += 1
            elif r['doubt'] != '0':
                out['doubtful_outside'] += 1
            elif keys[r['sign']]['grade'] in ('A', 'B'):
                out['ab_outside'] += 1
                ab = True
            else:
                out['c_outside'] += 1
        out['ab_runs'] += ab and not previous
        previous = ab
    out['distinct_codes'] = len({r['sign'] for r in tx if r['kind'] == 'code'})
    return dict(out)


def full_pages():
    """The Spanish page by page: clear text as transcribed, each supported cipher word in bold, and […] for every
    stretch of unread cipher, code or loss (runs of them give one […]). Words split at a line end are joined."""
    words = rows('words.tsv')
    cover = {}
    for c in aligned():
        cover.setdefault(c['label'], []).append(c['word'])
    result = []
    for page, group in groupby(rows('transcription.tsv'), lambda r: r['line'][:3]):
        out = []
        for r in group:
            if r['kind'] == 'clear':
                out.append(r['sign'])
                continue
            marks = cover.get(r['line'] + '.' + r['i'], [None]) if r['kind'] == 'sign' else [None]
            for w in marks:
                item = '[…]' if w is None else ('**', w)
                if not out or out[-1] != item:
                    out.append(item)
        text = ' '.join(x if isinstance(x, str) else '**' + words[x[1]]['spanish'] + '**' for x in out)
        text = re.sub(r'(\w)- -(\w)', r'\1\2', text).replace('** **', ' ')
        result.append('## ' + page + '\n\n' + text)
    return '\n\n'.join(result) + '\n'


if __name__ == '__main__':
    verify()
