"""Verify both transcriptions, the fixed rank and the frozen reading evidence."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/token-ledger.tsv'}


def text(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def records(name):
    with (HERE / name).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def project(wire, order):
    assert len(wire) == len(order) == 283 and set(wire) <= set('ABCDEFGHIJKLMNOPQRSTUVWXYZ?')
    result = [''] * len(wire)
    for wire_index, plain_index in enumerate(order):
        result[plain_index] = wire[wire_index]
    projection = ''.join(result)
    assert ''.join(projection[pos] for pos in order) == wire
    return projection


def positions(prior, cold):
    assert len(prior) == len(cold) == 57
    row_groups = text('evidence/ink-rows.txt').splitlines()
    cold_rows = records('evidence/8557.rows.tsv')
    assert len(row_groups) == len(cold_rows) == 9
    assert [g['glyphs'] for g in prior] == ' '.join(row_groups).split()
    assert [g['ink'] for g in cold] == ' '.join(r['groups'] for r in cold_rows).split()
    locations = []
    for group_number, (first, second) in enumerate(zip(prior, cold), 1):
        row, group = int(first['row']), int(first['group'])
        assert (row, group, group_number) == tuple(int(second[k]) for k in ('row', 'in_row', 'group'))
        assert second['pdf_page'] == '110' and second['folio'] == '810'
        assert first['start'] == second['start'] == str(len(locations) + 1)
        assert len(first['glyphs']) == len(second['ink']) == (3 if group_number == 57 else 5)
        assert first['glyphs'].count('?') == int(first['masks'])
        for letter in range(1, len(first['glyphs']) + 1):
            locations.append((row, group, group_number, letter))
        assert first['end'] == second['end'] == str(len(locations))
    assert sum(a['glyphs'] == b['ink'] for a, b in zip(prior, cold)) == 44
    return locations


@lru_cache(maxsize=1)
def verified():
    for line in text('evidence/freeze-hashes.txt').splitlines():
        digest, path = line.split(maxsplit=1)
        assert sha256((HERE / path).read_bytes()).hexdigest() == digest, path
    key = json.loads(text('key.json'))
    ranks = key['wire_block_for_each_plain_column_zero_based']
    width = key['width']
    assert width == len(ranks) == 19 and sorted(ranks) == list(range(width))
    assert ','.join(map(str, ranks)) == text('evidence/original-ranks.txt')
    prior, cold = records('evidence/groups.tsv'), records('evidence/8557.groups.tsv')
    locations = positions(prior, cold)
    wire, cold_wire = text('ciphertext.txt'), text('evidence/8557.txt')
    assert len(wire) == key['length'] == len(locations) and wire.count('?') == 10
    assert ''.join(g['glyphs'] for g in prior) == wire
    assert ''.join(g['ink'] for g in cold) == cold_wire and cold_wire.count('?') == 12
    assert wire.startswith('DVHOPKVEES') and wire.endswith('VRIOOSIPFLVPTNEOGC')
    order = sorted(range(len(wire)), key=lambda cell: (ranks[cell % width], cell))
    assert [len(wire[i::width]) for i in range(width)] == key['plaintext_column_lengths']
    projection, alternative = project(wire, order), project(cold_wire, order)
    assert projection == text('decryption.txt') and alternative == text('evidence/8557.cold.projection.txt')
    trace = sorted((plain + 1, wire_index + 1, *locations[wire_index], wire[wire_index], cold_wire[wire_index])
                   for wire_index, plain in enumerate(order))
    differences = []
    for plain, source, row, group, global_group, _, a, b in sorted(trace, key=lambda cell: cell[1]):
        if a == b and a != '?':
            continue
        status = 'both masked' if a == b else 'prior mask' if a == '?' else 'cold mask' if b == '?' else 'different'
        differences.append((row, group, global_group, source, plain, b, a, a, status))
    assert differences == [tuple(int(value) if i < 5 else value for i, value in enumerate(list(record.values())[:9]))
                           for record in records('evidence/comparison.tsv')]
    assert Counter(row[-1] for row in differences) == {'both masked': 9, 'different': 10, 'prior mask': 1, 'cold mask': 3}

    for stem, widths, repeats in (('55', range(12, 36), 3), ('55controls', [19], 40), ('55all', range(12, 36), 40)):
        rows = [row.split('\t') for row in text(f'recovery/{stem}.tsv').splitlines()]
        grid = {(str(trial), str(w)) for w in widths for trial in range(repeats)}
        assert len(rows) == len(grid) and {(row[1], row[2]) for row in rows} == grid
        winner = max((row for row in rows if row[1] == '0'), key=lambda row: float(row[3]))
        assert winner == ['6861', '0', '19', '0.618562', ','.join(map(str, ranks)), projection]

    offsets = []
    cursor = 0
    tokens = records('evidence/token-ledger.tsv')
    for token in tokens:
        literal = token['literal']
        assert literal == projection[cursor:cursor + len(literal)]
        offsets.append((cursor, token['status'], literal))
        cursor += len(literal)
    assert cursor == len(wire)
    assert Counter(status for _, status, _ in offsets) == {'exact': 12, 'repair': 22, 'unresolved': 5, 'marker': 20}
    assert Counter({status: sum(len(literal) for _, label, literal in offsets if label == status)
                    for status in ('exact', 'repair', 'unresolved', 'marker')}) == {
                        'exact': 45, 'repair': 186, 'unresolved': 12, 'marker': 40}
    spans = records('evidence/spans.frozen.tsv')
    assert ''.join(span['literal'] for span in spans) == projection
    assert all(span['literal'] == projection[int(span['start']) - 1:int(span['end'])] for span in spans)
    frozen = text('evidence/READING.frozen.md')
    russian = frozen.split('## Russian\n\n', 1)[1].split('\n\n## English', 1)[0]
    english = frozen.split('## English\n\n', 1)[1].split('\n\nThe projection', 1)[0]
    assert text('reading-ru.md').split('\n\n', 2)[-1] == russian
    assert text('translation.md').split('\n\n', 2)[-1] == english
    return offsets, trace


def mechanical():
    offsets, trace = verified()
    for start, status, literal in offsets:
        if status != 'marker':
            cells = [(str(trace[start + i][1]), None if glyph == '?' else glyph) for i, glyph in enumerate(literal)]
            yield str(start + 1), [cells]


def reading():
    offsets, _ = verified()
    return {str(start + 1): literal if status == 'exact' else '#' * len(literal)
            for start, status, literal in offsets if status != 'marker'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trace', action='store_true', help='emit one-based projection-to-ink coordinates')
    args = parser.parse_args()
    _, trace = verified()
    if args.trace:
        writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
        writer.writerow(('plain_pos', 'wire_pos', 'row', 'group_in_row', 'group', 'letter', 'fitted_ink', 'cold_ink'))
        writer.writerows(trace)
    else:
        print('Both 283-slot tapes invert under the fixed width-19 rank. 57 groups, 260/270 mutually legible slots agree.')
        print('39 non-service spans: 12 exact, 22 conjectural, 5 unresolved. 20 service and separator spans excluded.')
        print('All three job winners, 23 variant or masked positions, and both editorial texts match the frozen files.')


if __name__ == '__main__':
    main()
