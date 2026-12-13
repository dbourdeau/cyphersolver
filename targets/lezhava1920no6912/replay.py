"""Replay the two layouts, preserving the literal stream and the open object KAS."""
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / 'evidence'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'evidence/normalized-wire.txt', 'reading': 'evidence/frozen-spans.tsv'}


def read(name):
    return (HERE / name).read_text(encoding='utf-8').strip()


def rows(name):
    with (EVIDENCE / name).open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def ranks(name):
    key = json.loads(read(name))
    rank = key['wire_block_for_each_plain_column_zero_based']
    assert key['width'] == len(rank) == 13 and sorted(rank) == list(range(13))
    return rank


def route(length, rank):
    return sorted(range(length), key=lambda pos: rank[pos % len(rank)])


def decode(wire, rank):
    positions = route(len(wire), rank)
    plain = [''] * len(wire)
    for position, letter in zip(positions, wire):
        plain[position] = letter
    assert ''.join(plain[i] for i in positions) == wire
    return ''.join(plain)


def wire_positions(length, rank):
    return {plain + 1: wire for wire, plain in enumerate(route(length, rank), 1)}


def scores_match(name, rank, plain):
    for stem in ('short', 'shortlist'):
        with (HERE / 'recovery' / (stem + '.tsv')).open(newline='') as source:
            selected, = [row for row in csv.reader(source, delimiter='\t') if row[:3] == [name, '0', '13']]
        assert selected[4].split(',') == [str(r) for r in rank] and selected[5] == plain


@lru_cache(maxsize=1)
def verified():
    literal = read('ciphertext.txt')
    normalized = read('evidence/normalized-wire.txt')
    assert len(literal) == 127 and len(normalized) == 128
    assert normalized == literal[:47] + '?' + literal[47:]
    groups = rows('literal-groups.tsv')
    assert len(groups) == 26 and read('evidence/collated-groups.txt').split() == [g['literal'] for g in groups]
    cursor = 0
    for number, group in enumerate(groups, 1):
        assert int(group['group_index']) == number and int(group['first_position']) == cursor + 1
        end = int(group['last_position'])
        assert literal[cursor:end] == group['literal']
        cursor = end
    assert cursor == 127 and groups[9]['literal'] == 'LLTS' and groups[-1]['literal'] == 'IIQ'
    literal_key, normalized_key = ranks('evidence/literal-key.json'), ranks('key.json')
    assert normalized_key == literal_key[-1:] + literal_key[:-1]
    raw = decode(literal, literal_key)
    norm = decode(normalized, normalized_key)
    assert raw == read('evidence/literal-projection.txt') and norm == read('decryption.txt')
    scores_match('6910ink', literal_key, raw)
    scores_match('6910norm', normalized_key, norm)
    aligned_raw = '-' + raw
    different = [(i, a, b) for i, (a, b) in enumerate(zip(aligned_raw, norm), 1) if a != b]
    assert different == [(1, '-', 'O'), (14, 'O', 'P'), (27, 'P', 'I'),
                         (40, 'I', 'P'), (53, 'P', 'D'), (66, 'D', 'L'), (92, 'L', '?')]
    spans = rows('frozen-spans.tsv')
    cursor = 0
    counts = Counter()
    shared = []
    for span in spans:
        start, end = int(span['first']) - 1, int(span['last'])
        assert start == cursor and norm[start:end] == span['literal']
        if span['status'] == 'exact':
            assert span['expected'] == span['literal']
            counts['normalized'] += 1
            marker = span['literal'] in {'STOP', 'TRI', 'DEVIATQ', 'SHESTQ'}
            counts['normalized_lexical'] += not marker
            if aligned_raw[start:end] == span['literal']:
                shared.append(start)
                counts['shared'] += 1
                counts['shared_lexical'] += not marker
        cursor = end
    assert cursor == len(norm)
    assert counts == {'normalized': 17, 'normalized_lexical': 12, 'shared': 11, 'shared_lexical': 7}
    return raw, norm, literal_key, normalized_key, groups, spans, shared


def mechanical():
    _, norm, _, key, _, spans, _ = verified()
    positions = wire_positions(len(norm), key)
    return [('6910', [[(positions[i], None if norm[i - 1] == '?' else norm[i - 1])
                      for i in range(int(s['first']), int(s['last']) + 1)] for s in spans])]


def reading():
    _, _, _, _, _, spans, shared = verified()
    return {'6910': ' '.join(s['literal'] if int(s['first']) - 1 in shared
                             else '#' * len(s['literal']) for s in spans)}


def audit():
    raw, norm, raw_key, norm_key, groups, _, _ = verified()
    raw_positions = wire_positions(len(raw), raw_key)
    norm_positions = wire_positions(len(norm), norm_key)
    assert raw[48:51] == norm[49:52] == 'KAS'
    assert norm[52:56] == 'DLIA' and raw[51:55] == 'PLIA'
    for row in rows('term-cells.tsv'):
        n, r = int(row['normalized_position']), int(row['literal_position'])
        norm_wire, raw_wire = int(row['normalized_wire']), int(row['visible_wire'])
        assert n == r + 1 and raw[r - 1] == norm[n - 1] == row['letter']
        assert norm_positions[n] == norm_wire and raw_positions[r] == raw_wire
        assert norm_wire == raw_wire + 1 > 48
        group = groups[int(row['group']) - 1]
        assert row['group_text'] == group['literal']
        assert raw_wire == int(group['first_position']) + int(row['pitch']) - 1
        assert group['literal'][int(row['pitch']) - 1] == row['letter']
    files = {'ru': 'reading-ru.md', 'en': 'translation.md'}
    for row in rows('editorial-quotes.tsv'):
        quote, = [line[2:] for line in read(files[row['lang']]).splitlines() if line.startswith('> ')]
        assert quote == row['text']
    assert norm_positions[92] == 48
    print('Literal layout 127 letters and normalized layout 128 slots: both projections and inverses exact.')
    print('The 128-slot trial inserts an unknown at wire 48, projected 92. Seven aligned cells differ.')
    print('Both models put KAS on the same three visible wire cells (92, 102, 63); expansion open.')
    print('17 exact normalized occurrences, 11 shared; excluding STOP and spelled digits, 12 and 7.')


if __name__ == '__main__':
    audit()
