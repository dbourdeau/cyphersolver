"""Replay dispatch 8870 from the saved literal groups and verify the frozen ledger."""

from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    'key': 'key.json',
    'transcription': 'ciphertext.txt',
    'reading': 'evidence/frozen-spans.tsv',
}
SPAN_COUNTS = {'exact': 79, 'needs_repair': 59, 'unresolved': 5, 'marker': 22}
LETTER_COUNTS = {'exact': 414, 'needs_repair': 492, 'unresolved': 36, 'marker': 42}


def text(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def table(name, header=True):
    with (HERE / name).open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader if header else csv.reader
        return list(reader(handle, delimiter='\t'))


def frozen_section(name):
    return text('evidence/frozen-reading.md').split(f'## {name}\n', 1)[1].split('\n## ', 1)[0].strip()


@lru_cache(maxsize=1)
def verified():
    for record in text('evidence/freeze-hashes.txt').splitlines():
        digest, name = record.split(maxsplit=1)
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest, name

    key = json.loads(text('key.json'))
    width = key['width']
    ranks = key['wire_block_for_each_plain_column_zero_based']
    assert width == len(ranks) == 33 and sorted(ranks) == list(range(width))
    assert ranks == [int(rank) for rank in text('evidence/original-ranks.txt').split(',')]

    wire = text('ciphertext.txt')
    assert len(wire) == 984 and len(set(wire)) == 25 and wire.isascii() and wire.isalpha() and wire.isupper()
    groups = table('evidence/groups.tsv')
    rows = table('evidence/rows.tsv')
    assert len(groups) == 197 and len(rows) == 36
    locations, by_row = [], {}
    for i, group in enumerate(groups, 1):
        physical_row = group['pdf_page'], group['row']
        literal = group['group']
        row_groups = by_row.setdefault(physical_row, [])
        assert int(group['group_in_row']) == len(row_groups) + 1
        assert int(group['group_in_dispatch']) == i
        assert int(group['start']) == len(locations) + 1
        assert int(group['end']) == len(locations) + len(literal)
        assert int(group['length']) == len(literal)
        row_groups.append(literal)
        locations.extend(
            ':'.join((*physical_row, group['group_in_row'], str(letter)))
            for letter in range(1, len(literal) + 1)
        )
    assert by_row == {(r['pdf_page'], r['row']): r['groups'].split() for r in rows}
    assert Counter(page for page, row in by_row) == {'126': 17, '127': 19}
    assert Counter(group['pdf_page'] for group in groups) == {'126': 101, '127': 96}
    assert Counter(cell.split(':')[0] for cell in locations) == {'126': 505, '127': 479}
    irregular = [(g['pdf_page'], g['row'], g['group_in_row'], g['group'], int(g['start']), int(g['end']))
                 for g in groups if len(g['group']) != 5]
    assert irregular == [('127', '9', '1', 'NPVS', 706, 709),
                         ('127', '15', '3', 'AEAAIX', 865, 870),
                         ('127', '19', '6', 'UEIC', 981, 984)]
    assert ''.join(g['group'] for g in groups) == wire

    wire_order = sorted(range(len(wire)), key=lambda pos: (ranks[pos % width], pos))
    plain_to_wire = {plain: wire_pos for wire_pos, plain in enumerate(wire_order, 1)}
    heights = Counter(pos % width for pos in wire_order)
    assert [heights[col] for col in range(width)] == [30] * 27 + [29] * 6
    projection = ''.join(wire[plain_to_wire[pos] - 1] for pos in range(len(wire)))
    assert projection == text('decryption.txt') and ''.join(projection[pos] for pos in wire_order) == wire

    rankings = {'next6699': (48, range(11, 35), range(2)), 'large': (40, [33], range(40))}
    for stem, (count, widths, trials) in rankings.items():
        runs = table(f'recovery/{stem}.tsv', header=False)
        assert len(runs) == count
        assert {row[0] for row in runs} == {'6699ink'}
        assert {(int(row[2]), int(row[1])) for row in runs} == {(w, t) for w in widths for t in trials}
        winner = max((r for r in runs if r[1] == '0'), key=lambda r: float(r[3]))
        assert winner[2:4] == ['33', '1.00742']
        assert winner[4] == ','.join(map(str, ranks)) and winner[5] == projection
        assert float(winner[3]) > max(float(r[3]) for r in runs if r[1] != '0')

    spans = table('evidence/frozen-spans.tsv')
    trace = table('evidence/trace.tsv')
    assert len(trace) == len(spans)
    assert Counter(span['status'] for span in spans) == SPAN_COUNTS
    lengths = Counter()
    cursor = 0
    for span, traced in zip(spans, trace):
        start, end = int(span['first']), int(span['last'])
        literal = span['literal']
        assert start == cursor + 1 and end == cursor + len(literal)
        assert literal == projection[cursor:end]
        assert all(span[column] == traced[column] for column in span)
        wire_positions = [plain_to_wire[pos] for pos in range(cursor, end)]
        assert traced['wire_positions'] == ','.join(map(str, wire_positions))
        assert traced['ink_cells'] == ','.join(locations[pos - 1] for pos in wire_positions)
        lengths[span['status']] += len(literal)
        cursor = end
    assert cursor == len(wire) and lengths == LETTER_COUNTS
    assert text('evidence/frozen-segmentation.txt').split() == [span['literal'] for span in spans]
    for section, filename in (('Russian editorial reading', 'reading-ru.md'), ('English', 'translation.md')):
        assert text(filename).split('\n\n', 2)[-1] == frozen_section(section), filename
    return spans, plain_to_wire


def mechanical():
    spans, positions = verified()
    for span in spans:
        if span['status'] == 'marker':
            continue
        start = int(span['first']) - 1
        cells = [(str(positions[start + offset]), char) for offset, char in enumerate(span['literal'])]
        yield span['first'], [cells]


def reading():
    spans, _ = verified()
    return {
        span['first']: span['literal'] if span['status'] == 'exact' else '#' * len(span['literal'])
        for span in spans if span['status'] != 'marker'
    }


if __name__ == '__main__':
    verified()
    print('984 letters, 197 manuscript groups and 36 rows. Fixed width 33 round-trips all observed letters.')
    print('165 frozen spans: 79 exact, 59 needing repair, 5 unresolved, and 22 markers.')
    print('All 984 positional references, 88 recorded trial rows, and both bilingual extracts checked.')
