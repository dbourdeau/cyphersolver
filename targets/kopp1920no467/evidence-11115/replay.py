"""Replay both freezes, their physical collation and the marked reading adapter."""

from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/editorial.tsv'}
LEXICAL = {'exact', 'repair', 'unresolved'}


def text(relative):
    return (HERE / relative).read_text(encoding='utf-8').strip()


def table(relative):
    with (HERE / relative).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def check_frozen(directory, manifest):
    for line in text(f'{directory}/{manifest}').splitlines():
        expected, name = line.split(maxsplit=1)
        assert sha256((HERE / directory / name).read_bytes()).hexdigest() == expected, name


def body(relative):
    result = text(relative)
    assert re.fullmatch(r'[A-Z?]{275}', result), relative
    return result


@lru_cache(maxsize=1)
def verified():
    check_frozen('evidence/first', 'INK_FREEZE.sha256')
    check_frozen('evidence/cold', 'FROZEN_SHA256SUMS')
    check_frozen('evidence/cold', 'COLD_READING_SHA256SUMS')
    key = json.loads(text('key.json'))
    rank = key['wire_block_for_each_plain_column_zero_based']
    original_rank = (HERE / 'recovery/6695.revised.key').read_bytes()
    assert sha256(original_rank).hexdigest() == key['source_rank_sha256']
    assert list(map(int, original_rank.decode('ascii').strip().split(','))) == rank
    assert key['width'] == len(rank) == 25 and sorted(rank) == list(range(25))

    prior, cold = body('evidence/first/6718.txt'), body('ciphertext.txt')
    assert cold == body('evidence/cold/11115.txt')
    assert (prior.count('?'), cold.count('?')) == (16, 4)
    first_rows = table('evidence/first/ROWS.tsv')
    cold_rows = table('evidence/cold/rows.tsv')
    where = []
    for rows, groups_field, wire in ((first_rows, 'visible_groups', prior), (cold_rows, 'literal', cold)):
        groups = [row[groups_field].split() for row in rows]
        assert list(map(len, groups)) == [5, 6, 6, 6, 6, 6, 6, 6, 6, 2]
        assert ''.join(g for line in groups for g in line) == wire
        assert all(len(g) == 5 for line in groups for g in line)
        locations = [(int(row['pdf_page']), int(row['body_row']), j, k)
                     for row, line in zip(rows, groups) for j, g in enumerate(line, 1)
                     for k in range(1, len(g) + 1)]
        if where:
            assert where == locations
        where = locations
    assert Counter(page for page, *_ in where) == {19: 85, 20: 190}
    prior_groups = table('evidence/first/GROUPS.tsv')
    assert len(prior_groups) == 55
    for i, row in enumerate(prior_groups):
        assert int(row['start']) == 5*i+1 and int(row['end']) == 5*i+5
        assert row['literal'] == prior[5*i:5*i+5]
        assert tuple(int(row[name]) for name in ('pdf_page', 'body_row', 'group')) == where[5*i][:3]

    traversal = sorted(range(275), key=lambda i: (rank[i % 25], i))
    wire_for_plain = [0] * 275
    for wire_pos, plain_pos in enumerate(traversal, 1):
        wire_for_plain[plain_pos] = wire_pos
    projections = []
    for wire, output in ((prior, 'evidence/first/projection.txt'), (cold, 'decryption.txt')):
        plain = ''.join(wire[i-1] for i in wire_for_plain)
        assert plain == body(output) and ''.join(plain[i] for i in traversal) == wire
        projections.append(plain)

    changes = []
    for plain_index, ink_index in enumerate(wire_for_plain):
        old, new = prior[ink_index-1], cold[ink_index-1]
        if old != new:
            state = 'prior mask resolved' if old == '?' else 'new mask' if new == '?' else 'ink disagreement'
            changes.append((plain_index+1, ink_index, *where[ink_index-1], old, new, state))
    saved = table('evidence/cold/delta.tsv')
    assert [tuple(str(v) for v in row) for row in changes] == [tuple(row.values()) for row in saved]
    assert Counter(row[-1] for row in changes) == {'ink disagreement': 33, 'prior mask resolved': 13, 'new mask': 1}
    assert sum(x == y for x, y in zip(prior, cold)) == 228

    cursor = 0
    spans = []
    for row in table('evidence/editorial.tsv'):
        start, end = cursor, cursor + len(row['literal'])
        assert row['literal'] == projections[1][start:end]
        if row['status'] == 'exact':
            assert row['literal'] == row['proposed'] and '?' not in row['literal']
        elif row['status'] == 'repair':
            assert row['literal'] != row['proposed'] and row['proposed'].isalpha()
        elif row['status'] in {'unresolved', 'separator'}:
            assert not row['proposed']
        else:
            assert row['status'] == 'protocol'
        spans.append((start, end, row))
        cursor = end
    assert cursor == 275
    assert Counter(row['status'] for _, _, row in spans) == {
        'exact': 13, 'repair': 19, 'unresolved': 4, 'protocol': 8, 'separator': 10}
    profile = json.loads(text('../profile.json'))
    outcome, = (t for t in profile['outcome']['texts'] if t['doc'] == '6718')
    doc, = (d for d in profile['documents'] if d['id'] == '6718')
    assert (outcome['state'], outcome['cipher_words'], outcome['holes']) == ('decoded, not read', 36, 23)
    assert doc['read'] == 'not read'
    assert json.loads(text('../wires/467-key.json'))['wire_block_for_each_plain_column_zero_based'] == json.loads(text('key.json'))['wire_block_for_each_plain_column_zero_based']
    return spans, wire_for_plain


def mechanical():
    spans, positions = verified()
    for start, _, row in spans:
        if row['status'] in LEXICAL:
            units = [(str(positions[i]), char if char != '?' else None)
                     for i, char in enumerate(row['literal'], start)]
            yield str(start+1), [units]


def reading():
    spans, _ = verified()
    return {str(start+1): row['literal'] if row['status'] == 'exact' else
            '[...]' if row['status'] == 'unresolved' else f"[{row['proposed']}]"
            for start, _, row in spans if row['status'] in LEXICAL}


if __name__ == '__main__':
    verified()
    print('Both 275-position freezes round-trip under the unchanged rank; 47 physical differences checked.')
    print('Editorial segmentation: 36 lexical or gap spans, 13 exact, 19 repaired and 4 unresolved.')
    print('Eight protocol and ten separator spans are outside the lexical accounting.')
