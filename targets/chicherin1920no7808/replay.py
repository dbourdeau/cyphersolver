"""Replay the candidate order and preserve the frozen lexical accounting."""

from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/frozen-spans.tsv'}


def text(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def table(name):
    with (HERE / name).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def frozen_section(name):
    return text('evidence/frozen-reading.md').split(f'## {name}\n', 1)[1].split('\n## ', 1)[0].strip()


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text('key.json'))
    ranks = key['wire_block_for_each_plain_column_zero_based']
    assert key['width'] == len(ranks) == 25 and sorted(ranks) == list(range(25))
    wire = text('ciphertext.txt')
    rows = [line for line in text('evidence/ink-rows.txt').splitlines() if line and not line.startswith('#')]
    assert len(rows) == 22
    groups = table('evidence/groups.tsv')
    assert len(groups) == 108 and [g['literal'] for g in groups] == ' '.join(rows).split()
    assert len(wire) == 538 and len(set(wire)) == 25 and wire.isascii() and wire.isalpha() and wire.isupper()
    assert wire.startswith('OAVAIMBYEPSOOVGIKTIV') and wire.endswith('OAIIDCVSUIIAK')
    assert wire[420:430] == 'LOIMSLIKYO'
    assert Counter(g['pdf_page'] for g in groups) == {'134': 85, '135': 23}
    assert Counter(len(g['literal']) for g in groups) == {5: 107, 3: 1}

    locations = []
    for number, group in enumerate(groups, 1):
        assert int(group['group_index']) == number
        assert int(group['first_position']) == len(locations) + 1
        for letter, _ in enumerate(group['literal'], 1):
            locations.append((group, letter))
        assert int(group['last_position']) == len(locations)
    assert ''.join(g['literal'] for g in groups) == wire

    indices = sorted(range(len(wire)), key=lambda i: (ranks[i % len(ranks)], i))
    plain_to_wire = {plain: i for i, plain in enumerate(indices, 1)}
    projection = ''.join(wire[plain_to_wire[i] - 1] for i in range(len(wire)))
    assert projection == text('decryption.txt') and ''.join(projection[i] for i in indices) == wire
    for stage, trial_count in (('screen', 48), ('deep', 40)):
        with (HERE / 'recovery' / f'{stage}.tsv').open(encoding='ascii', newline='') as handle:
            trials = list(csv.reader(handle, delimiter='\t'))
        assert len(trials) == trial_count
        winner, = [row for row in trials if row[:3] == ['6704ink', '0', '25']]
        assert winner[4] == ','.join(map(str, ranks)) and winner[5] == projection

    lengths = Counter()
    spans = table('evidence/frozen-spans.tsv')
    expected_changes = []
    cursor = 0
    for row in spans:
        literal, proposed = row['literal'], row['reading']
        start, end = int(row['start']), int(row['end'])
        assert start == cursor + 1 and end == cursor + len(literal)
        assert literal == projection[cursor:end] and len(literal) == len(proposed)
        changes = []
        for pos, (old, new) in enumerate(zip(literal, proposed), start):
            if old == new:
                continue
            changes.append(f'{pos}:{old}>{new}')
            wire_pos = plain_to_wire[pos - 1]
            group, letter_in_group = locations[wire_pos - 1]
            assert group['literal'][letter_in_group - 1] == old
            expected_changes.append((str(pos), literal, old, new, str(wire_pos), group['pdf_page'], group['folio'],
                                     group['body_row'], group['group_in_row'], group['literal'], str(letter_in_group)))
        assert row['edit'] == ','.join(changes) and bool(changes) == ('repair' in row['status'])
        lengths[row['status']] += len(literal)
        cursor = end
    assert cursor == len(wire)
    assert lengths == {'exact': 412, 'repair': 92, 'separator': 9, 'separator-repair': 1, 'service': 16, 'service-repair': 8}
    assert Counter(row['status'] for row in spans) == {'exact': 62, 'repair': 12, 'separator': 9,
                                                      'separator-repair': 1, 'service': 3, 'service-repair': 1}
    assert len(expected_changes) == 18
    assert [tuple(row.values()) for row in table('evidence/repair-to-ink.tsv')] == expected_changes
    for section, filename in (('Russian', 'reading-ru.md'), ('English', 'translation.md')):
        assert text(filename).split('\n\n', 2)[-1] == frozen_section(section), filename
    return spans, plain_to_wire


def mechanical():
    spans, positions = verified()
    for row in spans:
        if row['status'] in ('exact', 'repair'):
            start = int(row['start']) - 1
            cells = [(str(positions[start + offset]), char) for offset, char in enumerate(row['literal'])]
            yield row['start'], [cells]


def reading():
    spans, _ = verified()
    return {row['start']: (row['literal'] if row['status'] == 'exact' else f"[{row['reading']}]")
            for row in spans if row['status'] in ('exact', 'repair')}


if __name__ == '__main__':
    verified()
    print('538 observed letters round-trip at width 25, with 108 manuscript groups.')
    print('74 lexical spans, 62 exact and 12 marked. 14 service or separator spans.')
    print('18 proposed substitutions map to the held transcription. Both bilingual texts match their freeze.')
