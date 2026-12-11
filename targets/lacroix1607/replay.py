"""Replay manuscript groups against the values attested in the interlinear glosses."""
import csv
from collections import defaultdict, Counter
from itertools import groupby
from pathlib import Path
import unicodedata

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.tsv', reading='decryption.tsv')
DIVIDED = True  # manuscript divisions are groups, sometimes shorter than lexical words
POLYPHONY = {}


def rows(filename):
    with (HERE / filename).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('j', 'i').replace('v', 'u')


def aligned():
    key = defaultdict(dict)
    for r in rows('key.tsv'):
        key[r['sign']].setdefault(fold(r['value']) if r['value'] != '*' else '*', r['value'])
    source = [(f"{r['line']}.{i:02d}", g.strip()) for r in rows('transcription.tsv')
              for i, g in enumerate(r['groups'].split('|'), 1)]
    for (label, group), item in zip(source, rows('decryption.tsv'), strict=True):
        if (label, group) != (item['id'], item['cipher']):
            raise ValueError(f'Transcription mismatch at {label}')
        if group.startswith('='):
            if item['status'] != 'clear':
                raise ValueError(label)
            yield item, [(None, group[1:].replace('_', ' '))]
            continue
        units = []
        for sign in group.split():
            values = list(key[sign].values())
            val = values[0] if len(values) == 1 else None
            if val == '*':
                val = units[-1][1] if units else None
            units.append((sign, val))
        if item['status'] == 'strict':
            if any(v is None for _, v in units) or fold(''.join(v for _, v in units)) != fold(item['reading']):
                raise ValueError(f"{label}: {units} do not give {item['reading']}")
        elif item['status'] != 'open' or item['reading'] != '[...]':
            raise ValueError(label)
        yield item, units


def mechanical():
    for item, units in aligned():
        if item['status'] != 'clear':
            yield item['id'], [units]


def reading():
    return {item['id']: item['reading'] for item, _ in aligned() if item['status'] != 'clear'}


def pairs():
    yield '# model: fr-1600-letters'
    yield '# source: Full signed ending. Uncredited signs and clear-script boundaries break the statistical sequence. REP copies its predecessor and has no fixed value.'
    for item, units in aligned():
        if item['status'] == 'clear':
            yield 'CLEAR\t?'
        else:
            for sign, value in units:
                yield sign + '\t' + (value if item['status'] == 'strict' and sign != 'REP' else '?')


def manuscript_lines():
    for loc, group in groupby(aligned(), lambda row: row[0]['id'].split('.')[0]):
        words = []
        for item, _ in group:
            text = item['reading']
            if item['status'] == 'clear':
                text = '*' + text + '*'
            if text != '[...]' or not words or words[-1] != text:
                words.append(text)
        yield loc, ' '.join(words)


def verify():
    counts = Counter(item['status'] for item, _ in aligned())
    assert counts == {'strict': 85, 'open': 86, 'clear': 22}, counts
    assert list(pairs()) == (HERE / 'validation.tsv').read_text().splitlines()
    for loc, text in manuscript_lines():
        assert f'## {loc}\n\n{text}\n' in (HERE / 'reading_fr.md').read_text(), loc
    hold = rows('may13.tsv')
    assert len(hold) == 78 and sum(r['outcome'] == 'exact' for r in hold) == 28
    print('85/171 cipher groups reproduced; 22 clear stretches excluded; 13 May comparison 28/78 exact.')


if __name__ == '__main__':
    verify()
