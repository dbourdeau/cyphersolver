"""Independently replay the preferred treatment, failed first screen, and selection sweep."""

import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
from random import Random
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
INK = HERE / 'ink'
SERIES = HERE / 'trials'
BASELINE = HERE / 'baseline'
READING = HERE / 'reading'
MODEL_HASH = '652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c'
FIRST_HASH = 'f22a0018e046f64663d2f81eff66c34e4f5fe937a35958bad26f006eace727c8'


def text(path):
    return path.read_text(encoding='utf-8').strip()


def table(path, header=True):
    with path.open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader if header else csv.reader
        return list(reader(handle, delimiter='\t'))


def mapping(count, ranks):
    """Return the received offset for each plaintext position."""
    height, extra = divmod(count, len(ranks))
    columns = [None] * len(ranks)
    cursor = 0
    for natural_col in sorted(range(len(ranks)), key=ranks.__getitem__):
        size = height + (natural_col < extra)
        columns[natural_col] = range(cursor, cursor + size)
        cursor += size
    assert cursor == count
    return [column[row] for row in range(height + bool(extra)) for column in columns if row < len(column)]


def forward(wire, order):
    return ''.join(wire[offset] for offset in order)


def inverse(projection, order):
    wire = [''] * len(projection)
    for letter, offset in zip(projection, order):
        wire[offset] = letter
    return ''.join(wire)


def objective(s, model):
    state = 27**3 - 1
    score = 0.0
    for letter in s:
        value = 26 if letter == '?' else ord(letter) - 65
        code = state * 27 + value
        score += model[code]
        state = code % 27**3
    return score / len(s)


def normalized(rows, drop, pad):
    stream, cells = [], []
    for row in rows:
        group = int(row['global_group'])
        if group in drop:
            continue
        body = row['projection']
        start = int(row['start'])
        label = f"{row['pdf_page']}:{row['body_row']}:{row['row_group']}"
        physical = [f'{start+i}@{label}:{i+1}' for i in range(len(body))]
        assert int(row['end']) == start + len(body) - 1
        if len(body) == 4 and pad is not None:
            body = body[:pad] + '?' + body[pad:]
            physical.insert(pad, f'pad@{label}:{pad}')
        stream.append(body)
        cells.extend(physical)
    return ''.join(stream), cells


def controls(first, wire, ranks, model):
    raw_map = mapping(len(first), ranks)
    raw_score = objective(forward(first, raw_map), model)
    assert forward(first, raw_map) == text(SERIES / 'transfer313.txt')
    raw_random = Random(19201016)
    known_positions = [i for i, c in enumerate(first) if c != '?']
    persistent = [first[i] for i in known_positions]
    raw_nulls = []
    for trial in range(1, 1000):
        raw_random.shuffle(persistent)
        shuffled = list(first)
        for offset, letter in zip(known_positions, persistent):
            shuffled[offset] = letter
        char_score = objective(forward(shuffled, raw_map), model)
        alt = ranks.copy()
        raw_random.shuffle(alt)
        order_score = objective(forward(first, mapping(len(first), alt)), model)
        raw_nulls.append((trial, char_score, order_score))
    raw_saved = table(SERIES / 'transfer313-controls.tsv', header=False)
    assert [[str(i), f'{a:.9f}', f'{b:.9f}'] for i, a, b in raw_nulls] == raw_saved
    raw_max = max(a for _, a, _ in raw_nulls), max(b for _, _, b in raw_nulls)
    assert raw_score < min(raw_max) and raw_score < 0.35
    print(f'First transfer: {raw_score:.12f}; maxima {raw_max[0]:.12f}, {raw_max[1]:.12f}; failed.')

    chosen_map = mapping(len(wire), ranks)
    chosen_score = objective(forward(wire, chosen_map), model)
    chosen_random = Random(19201111)
    fixed_nulls = []
    for _ in range(999):
        alt = ranks.copy()
        chosen_random.shuffle(alt)
        order_score = objective(forward(wire, mapping(len(wire), alt)), model)
        letters = [letter for letter in wire if letter != '?']
        chosen_random.shuffle(letters)
        fill = iter(letters)
        shuffled = ''.join(next(fill) if letter != '?' else '?' for letter in wire)
        fixed_nulls.append((objective(forward(shuffled, chosen_map), model), order_score))
    fixed_saved = table(SERIES / 'family41.controls.tsv', header=False)
    assert [[f'{a:.8f}', f'{b:.8f}'] for a, b in fixed_nulls] == fixed_saved
    fixed_max = max(a for a, _ in fixed_nulls), max(b for _, b in fixed_nulls)
    print(f'After selection: {chosen_score:.12f}; maxima {fixed_max[0]:.12f}, {fixed_max[1]:.12f}.')


def sweep_scores(source, goal, ranks, model):
    """Compute all offsets for a single change in length under the fixed order."""
    delta = goal - len(source)
    order = np.asarray(mapping(goal, ranks), dtype=np.int32)
    source_codes = np.asarray([26 if c == '?' else ord(c) - 65 for c in source] + [26], dtype=np.int32)
    cuts = np.arange(min(goal, len(source)) + 1, dtype=np.int32) if delta else np.array([0])
    indices = np.where(order < cuts[:, None], order,
                       np.where(order < cuts[:, None] + delta, len(source), order - delta))
    letters = source_codes[indices]
    previous = np.pad(letters, ((0, 0), (3, 0)), constant_values=26)
    ngrams = (previous[:, :-3] * 19683 + previous[:, 1:-2] * 729
              + previous[:, 2:-1] * 27 + letters)
    scores = model[ngrams].mean(axis=1, dtype=np.float64)
    best = int(scores.argmax())
    projection = ''.join('?' if n == 26 else chr(n + 65) for n in letters[best])
    return float(scores[best]), int(cuts[best]), projection


def sweep(rows, ranks, model):
    drops = {'a': {148, 149}, 'b': {150, 151}, 'both': set()}
    scores = {}
    saved = table(SERIES / 'fixed313.tsv', header=False)
    for score, label, goal, pivot, projection in saved:
        if label not in scores:
            treatment = label[4:-1]
            pad = {'0': None, '1': 0, '5': 4}[label[-1]]
            source, _ = normalized(rows, drops[treatment], pad)
            assert source == text(SERIES / 'streams' / f'{label}.txt')
            scores[label] = (source, {})
        source, by_length = scores[label]
        goal = int(goal)
        best = sweep_scores(source, goal, ranks, model)
        assert abs(best[0] - float(score)) < 1e-12 and best[1:] == (int(pivot), projection)
        by_length[goal] = best
    assert len(saved) == 176 and len(scores) == 8
    assert all(set(values) == set(range(986, 1008)) for _, values in scores.values())
    for length in (989, 990, 991, 999):
        best, label, pivot = max(
            (values[length][0], label, values[length][1]) for label, (_, values) in scores.items()
        )
        print(f'{length}: best score {best:.12f}, treatment {label}, cut {pivot}.')
    a = scores['6818a1'][1][990][2]
    b = scores['6818b1'][1][990][2]
    changes = [(i, x, y) for i, (x, y) in enumerate(zip(a, b), 1) if x != y]
    print(f'Retaining MESGP instead of MESPG changes these projected positions: {changes}.')


def donor_ranks():
    receipt = json.loads(text(BASELINE / 'pr2143-key-receipt.json'))
    for name, expected in receipt['git_blob_sha1_by_local_path'].items():
        data = (HERE / name).read_bytes()
        blob = sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        assert blob == expected, name
    key = json.loads(text(BASELINE / '467-key.json'))
    ranks = key['wire_block_for_each_plain_column_zero_based']
    rank_file = BASELINE / '6695.revised.key'
    assert ranks == [int(n) for n in text(rank_file).split(',')]
    assert key['serial'] == '467' and key['catalogue'] == '6695'
    assert key['width'] == len(ranks) == 25
    assert sorted(ranks) == list(range(25))
    assert sha256(rank_file.read_bytes()).hexdigest() == (
        'bd4d4a55621847bca4d1584e309ccb106f719c22a3f5ae8420c27ef7aafadbbf')
    print(f"Fixed donor rank matches both PR #{receipt['pr']} key blobs at {receipt['head']}.")
    return ranks


def collation(rows, projection, ranks, model):
    cold_rows = table(INK / 'independent/literal.tsv')
    counters = []
    groups = []
    service = {'100...', '150', 'KK', '200.', '41999', '{ADK?}'}
    for row in cold_rows:
        for token in row['typed_tokens'].split():
            if token[:1].isdigit():
                counters.append((token, len(groups)))
            if token not in service:
                groups.append(token.replace('.', '?'))
    assert counters == [('100...', 87), ('150', 137), ('200.', 189), ('41999', 201)]
    assert len(groups) == len(rows) == 201
    assert [len(g) for g in groups] == [len(row['projection']) for row in rows]
    assert ''.join(groups).count('?') == 35
    variants = [{**row, 'projection': body} for row, body in zip(rows, groups)]
    diffs = [
        (int(row['global_group']), row['projection'], body)
        for row, body in zip(rows, groups) if row['projection'] != body
    ]
    assert [n for n, _, _ in diffs] == [55, 64, 134, 187, 194]
    print(f'Cold comparison: 196/201 groups agree. Differences: {diffs}.')

    map990 = mapping(990, ranks)
    fixed = {}
    for witness, ledger in (('first', rows), ('independent', variants)):
        for pair, drop in (('a', {148, 149}), ('b', {150, 151})):
            for pad in (0, 4):
                tape, _ = normalized(ledger, drop, pad)
                assert tape[180:185] == '?????'
                rival = forward(tape[:180] + tape[185:], map990)
                value = objective(rival, model)
                fixed[witness, pair, pad] = (value, rival)
                print(f'{witness} repeat {pair}, pad {pad}: {value:.9f}.')
    cold_value, cold = fixed['independent', 'a', 0]
    changes = [(i, x, y) for i, (x, y) in enumerate(zip(projection, cold), 1) if x != y]
    assert abs(cold_value - 1.235441434) < 5e-10
    assert changes == [(36, '?', 'E'), (216, '?', 'L'), (712, 'R', 'N'),
                       (760, 'E', 'O'), (923, 'E', 'O')]
    print(f'Cold projection changes: {changes}.')

    words = [row['projection'] for row in rows
             if int(row['global_group']) not in {37, 148, 149}]
    shorts = [i for i, word in enumerate(words) if len(word) == 4]
    pad_trials = []
    for pads in product(range(5), repeat=2):
        trial = words.copy()
        for i, offset in zip(shorts, pads):
            word = trial[i]
            trial[i] = word[:offset] + '?' + word[offset:]
        pad_trials.append((objective(forward(''.join(trial), map990), model), pads))
    best = max(pad_trials)
    assert len(shorts) == 2 and len(pad_trials) == 25
    assert abs(best[0] - 1.228698940) < 5e-10
    print(f'Best of 25 internal pad choices: {best[0]:.9f} at {best[1]}.')

    tape, _ = normalized(rows, {148, 149}, 0)
    for i in range(0, len(tape), 5):
        if tape[i:i+5] == '?????':
            value = objective(forward(tape[:i] + tape[i+5:], map990), model)
            print(f'All-masked group deletion at {i}: {value:.9f}.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path, help='frozen scoring table or byte-identical rebuild')
    args = parser.parse_args()
    model_bytes = args.model.read_bytes()
    assert sha256(model_bytes).hexdigest() == MODEL_HASH
    model = array('f')
    model.frombytes(model_bytes)
    if sys.byteorder != 'little':
        model.byteswap()
    assert len(model) == 27**4
    ranks = donor_ranks()

    rows = table(INK / 'groups.tsv')
    assert [int(row['global_group']) for row in rows] == list(range(1, 202))
    assert [row['projection'] for row in rows[147:151]] == ['SVEEL', 'MESGP', 'SVEEL', 'MESPG']
    assert [row['global_group'] for row in rows if len(row['projection']) == 4] == ['37', '78', '187']
    raw, _ = normalized(rows, set(), None)
    assert raw == text(INK / '6818.txt') and (len(raw), raw.count('?')) == (1002, 37)
    raw_file = INK / 'first/6818.txt'
    assert sha256(raw_file.read_bytes()).hexdigest() == FIRST_HASH
    first = text(raw_file)
    assert len(first) == 1002 and first.count('?') == 35
    normal, physical = normalized(rows, {148, 149}, 0)
    assert normal == text(SERIES / 'streams/6818a1.txt')
    assert len(normal) == 995 and normal[180:185] == '?????'
    removed = physical[180:185]
    assert all('@105:5:3:' in identity for identity in removed)
    wire = normal[:180] + normal[185:]
    physical = physical[:180] + physical[185:]
    order = mapping(len(wire), ranks)
    projection = forward(wire, order)
    assert projection == text(READING / 'projection.txt') == text(SERIES / '6818.projection.txt')
    assert inverse(projection, order) == wire
    assert (len(wire), wire.count('?')) == (990, 35)
    trace = table(READING / 'TRACE.tsv', header=False)
    assert trace[0] == ['projected_position', 'literal', 'adjusted_wire_position', 'ink_cell']
    derived = [[str(i), wire[offset], str(offset + 1), physical[offset]]
               for i, offset in enumerate(order, 1)]
    assert trace[1:] == derived
    print(f'Raw {len(raw)}/{raw.count("?")}; normalized {len(normal)}/{normal.count("?")}; '
          f'preferred {len(wire)}/{wire.count("?")}.')
    print(f'Removed all-mask group at boundary 180: {removed}.')
    print(f'Retained pads map to {[n for n, offset in enumerate(order, 1) if physical[offset].startswith("pad@")]}.')
    print(f'Literal invertible projection: {len(projection)} positions.')
    controls(first, wire, ranks, model)
    sweep(rows, ranks, np.frombuffer(model, dtype=np.float32))
    collation(rows, projection, ranks, model)


if __name__ == '__main__':
    main()
