"""Read the LCVA tables and verify the five grouped replays with Python 3."""
from collections import defaultdict
from csv import DictReader
from pathlib import Path
import re
from string import ascii_lowercase
import unicodedata

HERE = Path(__file__).resolve().parent
MODES = {
    '6': ('1928', 'inverse'),
    '8': ('1928', 'direct'),
    '14': ('1928', 'direct'),
    '98': ('1930', 'direct'),
    '99': ('1930', 'direct'),
}
DIVIDED = False
SOURCES = {'key': 'keys.tsv', 'transcription': 'cipher/{number}.txt',
           'reading': 'readings/{number}.md', 'alignment': 'evidence/word-spans.tsv'}


def table(path):
    with (HERE / path).open(encoding='utf-8') as source:
        return list(DictReader(source, delimiter='\t'))


def body(path):
    return [line.split() for line in (HERE / path).read_text(encoding='utf-8').splitlines()
            if line.strip() and not line.startswith('#')]


def key(name, direction):
    rows = [r for r in table('keys.tsv') if r['key'] == name]
    assert [int(r['row']) for r in rows] == list(range(1, 11)), name
    results = []
    for row in rows:
        assert len(row['alphabet']) == 26 and set(row['alphabet']) <= set(ascii_lowercase), row
        alphabet = row['alphabet']
        if direction == 'direct':
            results.append(dict(zip(ascii_lowercase, alphabet)))
        else:
            results.append({letter: ascii_lowercase[alphabet.index(letter)]
                            for letter in ascii_lowercase if alphabet.count(letter) == 1})
    return results


def decode(lines, grid):
    group_index = 0
    for line in lines:
        output = []
        for group in line:
            output.append([(f'{(group_index + i) % 10 + 1}:{letter}',
                            grid[(group_index + i) % 10].get(letter))
                           for i, letter in enumerate(group)])
            group_index += 1
        yield output


def render(lines, grid):
    return '\n'.join(' '.join(''.join(value or '?' for _, value in group)
                              for group in line)
                     for line in decode(lines, grid)) + '\n'


def message(number):
    return body(f'cipher/{number}.txt'), key(*MODES[number])


def spans(number):
    return [r for r in table('evidence/word-spans.tsv') if r['telegram'] == number]


def edition_tokens(number):
    path = HERE / f'readings/{number}.md'
    return re.findall(r'\[[^\]]+\]|[^\W\d_]+', path.read_text(encoding='utf-8'))


def split_aligned(number):
    lines, grid = message(number)
    stream = [pair for line in decode(lines, grid) for group in line for pair in group]
    pos = 0
    tokens = edition_tokens(number)
    alignment = spans(number)
    assert len(tokens) == len(alignment), number
    for i, (token, span) in enumerate(zip(tokens, alignment), 1):
        assert span['edition'] == token, (number, i, token, span)
        length = len(span['literal'])
        units = stream[pos:pos + length]
        assert ''.join(value or '?' for _, value in units) == span['literal'], (number, i, span)
        yield f'{number}.{i}', units, span
        pos += length
    assert pos == len(stream), (number, pos, len(stream))


def mechanical():
    for number in MODES:
        for label, units, _ in split_aligned(number):
            yield label, [units]


def reading():
    result = {}
    for number in MODES:
        for label, _, span in split_aligned(number):
            token = span['edition']
            result[label] = ('[...] ' * int(span['words'])).strip() if token.startswith('[…') else token
    return result


def fold(token):
    return ''.join(c for c in unicodedata.normalize('NFD', token.lower()) if c in ascii_lowercase)


def word_count(number):
    words = holes = 0
    for _, _, span in split_aligned(number):
        size = int(span['words'])
        words += size
        if span['edition'].startswith('['):
            holes += size
        else:
            assert size == 1 and fold(span['edition']) == span['literal'], span
    return words, holes


def comparison():
    groups, oct_key = message('98')
    row = groups[0]
    yield '98 separate final l', render(groups, oct_key).strip()
    yield '98 joined final l', render([row[:-2] + [''.join(row[-2:])]], oct_key).strip()
    yield '98 final glyph outside cipher', render([row[:-1]], oct_key).strip()
    earlier_grid = oct_key.copy()
    earlier_grid[1] = dict(oct_key[1], e='y')
    yield '98 earlier reading of 1930 row 2 column E', render(groups, earlier_grid).strip()
    yield '103 literal dated A', render(body('evidence/control-103.txt'), oct_key).strip()
    old = defaultdict(list)
    for item in table('evidence/1931-cipher.tsv'):
        old[item['telegram']].append(item['literal_groups'].split())
    for number, lines in old.items():
        for name in ('1928', '1930', '1931-B'):
            for direction in ('direct', 'inverse'):
                yield f'{number} {name} {direction}', render(lines, key(name, direction)).strip()


def comparisons_text():
    return ''.join(f'== {label} ==\n{value}\n' for label, value in comparison())


def main():
    print('Telegram  Exact / word slots  Holes')
    total = total_holes = 0
    for number in MODES:
        literal = render(*message(number))
        assert literal == (HERE / f'cipher/{number}-literal.txt').read_text(encoding='utf-8'), number
        words, holes = word_count(number)
        total += words
        total_holes += holes
        print(f'{number:>8}  {words - holes:>5} / {words:>2}        {holes}')
    assert comparisons_text() == (HERE / 'evidence/comparisons.txt').read_text(encoding='utf-8')
    print(f'   Total  {total - total_holes:>5} / {total:>2}        {total_holes}')


if __name__ == '__main__':
    main()
