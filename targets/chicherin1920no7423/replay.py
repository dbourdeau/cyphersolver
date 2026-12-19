"""Replay the provisional 7423 order and distinguish visible cells from fitted masks."""

from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/frozen-spans.tsv'}
SPAN_COUNTS = {'exact': 33, 'needs_repair': 34, 'unresolved': 1, 'marker': 11}
LETTER_COUNTS = {'exact': 173, 'needs_repair': 285, 'unresolved': 6, 'marker': 16}


def text(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def table(name, header=True):
    with (HERE / name).open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader if header else csv.reader
        return list(reader(handle, delimiter='\t'))


def check_hashes(name, directory):
    for line in text(name).splitlines():
        digest, filename = line.split(maxsplit=1)
        assert sha256((directory / filename).read_bytes()).hexdigest() == digest, filename


def ledger(groups, rows, short_pad):
    stream, normalized, cells = [], [], []
    by_row = {}
    cursor = 1
    for ordinal, row in enumerate(groups, 1):
        physical_row = row['pdf_page'], row['row']
        written = by_row.setdefault(physical_row, [])
        group = row['group']
        label = ':'.join((*physical_row, row['group_in_row']))
        assert int(row['group_in_row']) == len(written) + 1
        assert int(row['group_in_dispatch']) == ordinal
        assert int(row['start']) == cursor and int(row['end']) == cursor + len(group) - 1
        assert int(row['length']) == len(group)
        group_cells = [f'{cursor + offset}@{label}:{offset + 1}' for offset in range(len(group))]
        if len(group) != 5:
            assert (ordinal, group) in {(62, 'EV'), (78, 'ALSA')}
            pad = 5 - len(group)
            index = min(short_pad, len(group))
            normalized.append(group[:index] + '?' * pad + group[index:])
            group_cells[index:index] = [f'short@{label}'] * pad
        else:
            normalized.append(group)
        cells.extend(group_cells)
        written.append(group)
        stream.append(group)
        cursor += len(group)
    assert by_row == {(r['pdf_page'], r['row']): r['groups'].split() for r in rows}
    assert Counter(page for page, _ in by_row) == {'9': 11, '10': 3}
    assert Counter(row['pdf_page'] for row in groups) == {'9': 75, '10': 20}
    assert Counter({page: sum(len(r['group']) for r in groups if r['pdf_page'] == page) for page in ('9', '10')}) == {'9': 372, '10': 99}
    return ''.join(stream), ''.join(normalized), cells


def frozen_section(name):
    return text('evidence/frozen-reading.md').split(f'## {name}\n', 1)[1].split('\n## ', 1)[0].strip()


@lru_cache(maxsize=1)
def verified():
    check_hashes('evidence/freeze-hashes.txt', HERE)
    check_hashes('evidence/first-pass/freeze-hashes.txt', HERE / 'evidence/first-pass')
    key = json.loads(text('key.json'))
    width = key['width']
    ranks = key['wire_block_for_each_plain_column_zero_based']
    assert width == len(ranks) == 25 and sorted(ranks) == list(range(width))
    assert ranks == [int(rank) for rank in text('evidence/original-ranks.txt').split(',')]
    short_pad = key['short_group_mask_after_written_letters']
    assert short_pad == 1 and key['chosen_stream'] == '6888try1'
    groups = table('evidence/groups.tsv')
    rows = table('evidence/rows.tsv')
    early_groups = table('evidence/first-pass/groups.tsv')
    early_rows = table('evidence/first-pass/ROWS.tsv')
    first, _, _ = ledger(early_groups, early_rows, short_pad)
    assert first == text('evidence/first-pass/6888.txt') == text('recovery/streams/6888ink.txt')
    wire, normalized, cells = ledger(groups, rows, short_pad)
    assert all(wire == text(path) for path in ('ciphertext.txt', 'recovery/streams/6888final.txt',
                                                'recovery/streams/6888vetted.txt'))
    assert len(wire) == len(first) == 471 and wire.count('?') == 8
    differences = [(pos, old, new) for pos, (old, new) in enumerate(zip(first, wire), 1) if old != new]
    assert differences == [(59, 'N', '?'), (65, 'V', '?'), (339, 'E', 'C'), (395, 'E', '?'), (396, 'E', '?')]
    assert len(normalized) == 475 and normalized.count('?') == 12
    for offset in range(6):
        _, alternate, _ = ledger(groups, rows, offset)
        assert alternate == text(f'recovery/streams/6888try{offset}.txt')

    pivot = key['five_slot_band_after_normalized_wire_position']
    assert pivot == 400 and key['five_slot_band_after_written_wire_position'] == 396
    assert cells[pivot - 1:pivot + 1] == ['396@10:1:5:5', '397@10:1:6:1']
    expanded = normalized[:pivot] + '?' * 5 + normalized[pivot:]
    cells[pivot:pivot] = ['model-gap@396|397'] * 5
    assert len(expanded) == 480 and expanded.count('?') == 17
    assert normalized[398:400] == '??' and expanded == normalized[:398] + '?' * 5 + normalized[398:]
    assert expanded[:pivot] + expanded[pivot + 5:] == normalized
    assert ''.join(letter for letter, cell in zip(expanded, cells) if cell[0].isdigit()) == wire

    ordered = sorted(range(len(expanded)), key=lambda pos: (ranks[pos % width], pos))
    plain_to_wire = {plain: wire_pos for wire_pos, plain in enumerate(ordered, 1)}
    heights = Counter(pos % width for pos in ordered)
    assert [heights[col] for col in range(width)] == [20] * 5 + [19] * 20
    projection = ''.join(expanded[plain_to_wire[pos] - 1] for pos in range(len(expanded)))
    assert projection == text('decryption.txt') and ''.join(projection[pos] for pos in ordered) == expanded
    positions = [pos for pos in range(1, len(expanded) + 1) if pivot < plain_to_wire[pos - 1] <= pivot + 5]
    assert positions == [7, 32, 57, 449, 474]
    for stage, count in [('v3', 70), ('6888v', 40)]:
        runs = table(f'recovery/{stage}.tsv', header=False)
        assert len(runs) == count
        winner, = [r for r in runs if r[:3] == ['6888try1', '0', '25']]
        assert winner[3:] == ['1.21812', ','.join(map(str, ranks)), projection, '400']

    trace = table('evidence/trace.tsv')
    assert len(trace) == len(projection)
    for pos, row in enumerate(trace, 1):
        wire_position = plain_to_wire[pos - 1]
        assert (int(row['projection_position']), row['literal'], int(row['expanded_wire_position']), row['source_cell']) == (
            pos, projection[pos - 1], wire_position, cells[wire_position - 1]
        )

    spans = table('evidence/frozen-spans.tsv')
    assert Counter(span['status'] for span in spans) == SPAN_COUNTS
    lengths = Counter()
    cursor = 0
    for span in spans:
        literal = span['literal']
        assert int(span['first']) == cursor + 1 and int(span['last']) == cursor + len(literal)
        assert literal == projection[cursor:int(span['last'])]
        assert span['status'] != 'exact' or '?' not in literal
        lengths[span['status']] += len(literal)
        cursor = int(span['last'])
    assert cursor == 480 and lengths == LETTER_COUNTS
    assert text('evidence/frozen-segmentation.txt').split() == [span['literal'] for span in spans]
    for section, filename in (('Russian', 'reading-ru.md'), ('English', 'translation.md')):
        assert text(filename).split('\n\n', 2)[-1] == frozen_section(section), filename
    return spans, trace


def mechanical():
    spans, trace = verified()
    for span in spans:
        if span['status'] == 'marker':
            continue
        cells = trace[int(span['first']) - 1:int(span['last'])]
        yield span['first'], [[(cell['expanded_wire_position'], None if cell['literal'] == '?' else cell['literal'])
                               for cell in cells]]


def reading():
    spans, _ = verified()
    return {span['first']: span['literal'] if span['status'] == 'exact' else '#' * len(span['literal'])
            for span in spans if span['status'] != 'marker'}


if __name__ == '__main__':
    verified()
    print('471 written positions (8 masks), 475 after short-group padding (12 masks), 480 after fitting the band (17 masks).')
    print('95 groups, both frozen ink passes, 480 traced positions and the fixed width-25 inversion checked.')
    print('79 frozen spans: 33 exact, 34 needing repair, 1 unresolved and 11 markers.')
