"""Replay the original sign labels and the image-based refinements on both faces."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(filename):
    with (HERE / filename).open(encoding='utf-8') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def decode():
    key = {r['label']: r for r in rows('key.tsv')}
    changes = {(r['folio_line'], int(r['position'])): r for r in rows('shape_review.tsv')}
    output = []
    for row in rows('transcription.tsv'):
        line = row['folio_line']
        first, revised, values = [], [], []
        for i, sign in enumerate(row['signs'].split(), 1):
            label = sign.lstrip('?')
            first.append(key[label]['solver'])
            correction = changes.pop((line, i), None)
            if correction:
                assert sign == correction['original_label'], (line, i, sign)
                label = correction['revised_label']
            revised.append(label)
            values.append(key[label]['working_value'])
        output.append((line, row['signs'], ''.join(first), ' '.join(revised), ''.join(values)))
    assert not changes
    return output


# Interface for docs/_replay.py. The manuscript runs on. Use one span
# per editorial word so that a gap cannot pull in signs from the next.
DIVIDED = False
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.tsv + shape_review.tsv',
    'reading': 'reading_es.txt + word_alignment.tsv',
}


def text_words(reading):
    body = '\n'.join(line for line in reading.splitlines() if not line.startswith('#'))
    clear = re.findall(r'⟨([^⟩]+)⟩', body)
    # Check brackets as well as the spelling in the published Spanish text.
    cipher_body = re.sub(r'⟨[^⟩]*⟩', '', body)
    tokens = re.findall(r'\[\?[^]]+\]|\w+', cipher_body.casefold())
    return tokens, clear


def spans():
    for row in rows('word_alignment.tsv'):
        if row['status'] in ('read', 'probable', 'unread'):
            yield row['from'], slice(int(row['first']) - 1, int(row['last']))


def reading():
    words, _ = text_words((HERE / 'reading_es.txt').read_text(encoding='utf-8'))
    return dict(zip((label for label, _ in spans()), words, strict=True))


def mechanical():
    units = [(sign, None if value == '?' else value)
             for line in decode()
             for sign, value in zip(line[3].split(), line[4], strict=True)]
    return [(label, [units[span]]) for label, span in spans()]


if __name__ == '__main__':
    import sys
    data = decode()
    if '--check' in sys.argv:
        stored = [tuple(r.values()) for r in rows('decipherment.tsv')]
        assert data == stored
        import unicodedata
        plain = ''.join(row[-1] for row in data)
        locations = [f'{row[0]}.{i}' for row in data
                     for i in range(1, len(row[1].split())+1)]
        end = 0
        statuses = Counter()
        cipher_positions = 0
        clear_words = []
        for r in rows('word_alignment.tsv'):
            start = int(r['first']) - 1
            assert start == end
            end = int(r['last'])
            assert (locations[start], locations[end-1]) == (r['from'], r['to'])
            assert plain[start:end] == r['working_decode']
            statuses[r['status']] += 1
            status = r['status']
            if status in ('read', 'probable', 'unread'):
                cipher_positions += end - start
            elif status in ('clear', 'clear-probable'):
                word = r['reading']
                clear_words.append(word if status == 'clear' else f'[?{word}]')
            else:
                assert status == 'mark', status
            if status == 'read':
                word = unicodedata.normalize('NFKD', r['reading'].lower())
                word = ''.join(c for c in word if not unicodedata.combining(c))
                assert word.replace('v','u').replace('y','i') == plain[start:end]
        assert end == len(plain) == len(locations)
        profile = json.loads((HERE / 'profile.json').read_text())
        outcome = profile['outcome']
        entry = outcome['texts'][0]
        assert profile['documents'][0]['length']['tokens'] == cipher_positions
        holes = statuses['probable'] + statuses['unread']
        cipher_words = statuses['read'] + holes
        assert (entry['cipher_words'], entry['holes']) == (cipher_words, holes)
        assert entry['read_share'] == outcome['fraction_read'] == round(statuses['read'] / cipher_words, 6)
        assert entry['clear_markup'] == '⟨⟩'
        reading = (HERE / entry['reading']).read_text()
        tokens, clear_words_in_text = text_words(reading)
        assert clear_words_in_text == clear_words
        expected = [r['reading'] if r['status'] == 'read' else '[?' + r['reading'] + ']'
                    for r in rows('word_alignment.tsv')
                    if r['status'] in ('read', 'probable', 'unread')]
        assert tokens == [word.casefold() for word in expected]
        reviewed_lines = {row[0]: list(zip(row[3].split(), row[-1])) for row in data}
        heading = []
        for i, sign in enumerate(rows('heading.tsv'), 1):
            assert int(sign['position']) == i
            line = sign['body_line']
            index = int(sign['body_position']) - 1
            label, value = reviewed_lines[line][index]
            assert (label, value) == (sign['reviewed_label'], sign['value'])
            heading.append(value)
        assert ''.join(heading) == 'sccm'
        print('OK:', len(data), 'lines,', end, 'body positions;', dict(statuses))
        print(f"{statuses['read']}/{cipher_words} cipher words read, {holes} holes, {cipher_positions} cipher positions")
        print('Separate recto heading:', '.'.join(heading).upper())
    else:
        writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
        writer.writerow(['folio_line','cipher_groups','trial_76','reviewed_groups','working_decode'])
        writer.writerows(data)
