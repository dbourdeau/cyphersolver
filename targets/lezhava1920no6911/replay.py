"""Apply the frozen order to both witnesses and retain both terminal-dot layouts."""
import argparse
from collections import Counter
import csv
from functools import lru_cache
from io import StringIO
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / 'evidence'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/frozen-spans.tsv'}


def rows(name):
    with (EVIDENCE / name).open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def text(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def order_for(size, ranks):
    return sorted(range(size), key=lambda position: ranks[position % len(ranks)])


def decode(wire, ranks):
    positions = order_for(len(wire), ranks)
    plain = [''] * len(wire)
    for position, letter in zip(positions, wire):
        plain[position] = letter
    assert ''.join(plain[position] for position in positions) == wire
    return ''.join(plain)


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text('key.json'))
    ranks = key['wire_block_for_each_plain_column_zero_based']
    assert key['width'] == len(ranks) == 26 and sorted(ranks) == list(range(26))
    wire = text('ciphertext.txt')
    typed = text('evidence/typescript-wire.txt')
    assert len(wire) == 309 and len(typed) == 175 and typed.endswith('?XIRQ')
    for name, stream, count in (('manuscript-groups.tsv', wire, 62), ('typescript-groups.tsv', typed, 35)):
        ledger = rows(name)
        assert len(ledger) == count
        cursor = 0
        for number, row in enumerate(ledger, 1):
            assert int(row['group_index']) == number and int(row['first_position']) == cursor + 1
            cursor += len(row['literal'])
            assert int(row['last_position']) == cursor and stream[cursor - len(row['literal']):cursor] == row['literal']
        assert cursor == len(stream)
    projection = decode(wire, ranks)
    assert projection == text('decryption.txt')
    for stem in ('screen', 'deep'):
        with (HERE / 'recovery' / (stem + '.tsv')).open(encoding='ascii', newline='') as source:
            rows_at_width = [r for r in csv.reader(source, delimiter='\t') if r[:3] == ['6909ink6909', '0', '26']]
        winner, = rows_at_width
        assert winner[4].split(',') == [str(rank) for rank in ranks] and winner[5] == projection
    assert projection.startswith('OTXLEJAVYXSTOP') and projection.endswith('NOMERVOSEMQDVAODINXLEJAVAX')
    spans = rows('frozen-spans.tsv')
    cursor = 0
    for row in spans:
        assert int(row['start']) == cursor + 1
        end = int(row['end'])
        assert projection[cursor:end] == row['projection']
        cursor = end
    assert cursor == len(projection)
    frozen = text('evidence/frozen-reading.md')
    sections = ('## Russian edition', '## English rendering')
    for section, name in zip(sections, ('reading-ru.md', 'translation.md')):
        expected = quote(frozen.split(section, 1)[1].split('\n## ', 1)[0])
        assert expected and quote(text(name)) == expected, name
    return ranks, wire, typed, projection, spans


def quote(markdown):
    return [line for line in markdown.splitlines() if line.startswith('> ')]


def mechanical():
    ranks, wire, _, project, spans = verified()
    inverse = wire_positions(len(wire), ranks)
    return [('6909', [[(inverse[i], project[i])
                      for i in range(int(s['start']) - 1, int(s['end']))] for s in spans])]


def reading():
    _, _, _, _, spans = verified()
    return {'6909': ' '.join(s['projection'] if s['status'] == 'exact' else '#' * len(s['projection']) for s in spans)}


def wire_positions(length, ranks):
    return {plain: wire for wire, plain in enumerate(order_for(length, ranks), 1)}


def row_status(hand, typed):
    if typed == '.':
        return 'uncovered'
    if typed == '?':
        return 'masked'
    return 'agree' if hand == typed else 'substitution'


def audit():
    ranks, wire, typed, project, spans = verified()
    alignment = rows('witness-alignment.tsv')
    assert len(alignment) == 35 and ''.join(r['part7'] for r in alignment) == typed
    assert ''.join(r['part6'] for r in alignment) == wire[135:]
    assert all(int(r['part6_group']) == int(r['part7_group']) + 27 for r in alignment)
    assert sum(int(r['gap']) for r in alignment) == 1 and alignment[-1]['gap'] == '1'
    typed_suffix = typed[:-5] + typed[-4:]
    sparse = decode('.' * 135 + typed_suffix, ranks)
    assert sparse == text('evidence/typescript-projection.txt')
    positions = wire_positions(len(wire), ranks)
    statuses = [row_status(a, b) for a, b in zip(project, sparse)]
    assert Counter(statuses) == {'agree': 158, 'substitution': 13, 'masked': 3, 'uncovered': 135}
    span_at = {i: s['projection'] for s in spans for i in range(int(s['start']) - 1, int(s['end']))}
    variants = StringIO()
    writer = csv.writer(variants, delimiter='\t', lineterminator='\n')
    writer.writerow(('projection_pos', 'wire_pos', 'part6', 'part7', 'frozen_span'))
    for i, status in enumerate(statuses):
        if status in ('substitution', 'masked'):
            writer.writerow((i + 1, positions[i], project[i], sparse[i], span_at[i]))
    assert variants.getvalue().strip() == text('evidence/witness-variants.tsv')
    assert (project[27], sparse[27], positions[27]) == ('T', 'I', 144)
    assert (project[125], sparse[125], positions[125]) == ('M', 'U', 243)
    supported_replacements = []
    for row in rows('commodity-cells.tsv'):
        i = int(row['projection_position']) - 1
        wire_slot = positions[i]
        group, pitch = divmod(wire_slot - 1, 5)
        assert (wire_slot, group + 1, pitch + 1) == tuple(
            int(row[label]) for label in ('wire_position', 'part6_group', 'group_slot')
        )
        assert (project[i], sparse[i].replace('.', '-')) == (row['part6_value'], row['part7_aligned_value'])
        if row['alternate_support']:
            assert row['proposed_replacement'] == sparse[i]
            supported_replacements.append((i + 1, sparse[i]))
    assert supported_replacements == [(126, 'U')]
    manuscript_dot = decode(wire[:-4] + '?' + wire[-4:], ranks)
    assert manuscript_dot == text('evidence/manuscript-projection-310.txt')
    assert sum(a == b for a, b in zip(project, manuscript_dot)) == 289
    outputs = {
        'hybrid-projection-309.txt': decode(wire[:135] + typed_suffix, ranks),
        'hybrid-projection-310.txt': decode(wire[:135] + typed, ranks),
    }
    totals = Counter(s['status'] for s in spans)
    cells = Counter()
    for s in spans:
        cells[s['status']] += len(s['projection'])
    assert totals == {'exact': 23, 'marker': 21, 'restored': 14, 'open': 1}
    assert cells == {'exact': 141, 'marker': 39, 'restored': 121, 'open': 8}
    print('309-position manuscript replay and inverse exact; width 26.')
    print('Typed grid: 158/171 legible positions match, 13 substitutions, three masks, 135 uncovered.')
    print('Both 310-position alternatives round-trip, including the preserved terminal dot as an unknown.')
    print('Manuscript with terminal dot: 289 same-position letters among the first 309.')
    print('Frozen annotation: 23 exact, 21 protocol markers, 14 restored and one open span.')
    return outputs


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--write-hybrids', action='store_true')
    args = cli.parse_args()
    for name, projection in audit().items():
        path = EVIDENCE / name
        if args.write_hybrids:
            path.write_bytes((projection + '\n').encode('ascii'))
        else:
            assert path.read_bytes() == (projection + '\n').encode('ascii')
