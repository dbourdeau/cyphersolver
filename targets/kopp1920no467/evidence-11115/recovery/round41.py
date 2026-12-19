"""Recompute the fixed-order test and every archived randomized comparison."""

from array import array
from hashlib import sha256
from pathlib import Path
from random import Random
import argparse
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = {letter: i for i, letter in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ?')}


def load_table(path):
    expected = (HERE / 'model-hash.txt').read_text().split()[0]
    data = path.read_bytes()
    assert sha256(data).hexdigest() == expected
    weights = array('f')
    weights.frombytes(data)
    if sys.byteorder == 'big':
        weights.byteswap()
    assert len(weights) == 27**4
    return weights


def score(projection, weights):
    state = 27**3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + ALPHABET[glyph]
        total += weights[index]
        state = index % 27**3
    return total / len(projection)


def reorder(wire, rank):
    traversal = sorted(range(len(wire)), key=lambda i: (rank[i % len(rank)], i))
    plain = ['?'] * len(wire)
    for i, glyph in zip(traversal, wire):
        plain[i] = glyph
    assert ''.join(plain[i] for i in traversal) == wire
    return ''.join(plain)


def run(table_path):
    weights = load_table(table_path)
    rank = [int(x) for x in (HERE / '6695.revised.key').read_text().split(',')]
    assert sorted(rank) == list(range(25))
    first = (TARGET / 'evidence/first/6718.txt').read_text().strip()
    assert len(first) == 275 and first.count('?') == 16
    plain = reorder(first, rank)
    assert plain == (TARGET / 'evidence/first/projection.txt').read_text().strip()
    rng = Random(19201218)
    scores = []
    for _ in range(9999):
        trial_rank = rank.copy()
        rng.shuffle(trial_rank)
        letters = [glyph for glyph in first if glyph != '?']
        rng.shuffle(letters)
        shuffled = iter(letters)
        trial_wire = ''.join('?' if glyph == '?' else next(shuffled) for glyph in first)
        scores.append((score(reorder(first, trial_rank), weights), score(reorder(trial_wire, rank), weights)))
    rows = ''.join(f'{i}\t{a:.8f}\t{b:.8f}\n' for i, (a, b) in enumerate(scores, 1))
    assert rows.encode('ascii') == (HERE / '6718-controls.tsv').read_bytes()
    observed = score(plain, weights)
    order_max = max(a for a, _ in scores)
    shuffle_max = max(b for _, b in scores)
    assert observed > max(order_max, shuffle_max)
    print(f'First ink fixed rank {observed:.9f}; random rank max {order_max:.9f}; '
          f'shuffled letters max {shuffle_max:.9f}; 9,999 + 9,999 exact rows')
    cold = (TARGET / 'ciphertext.txt').read_text().strip()
    cold_plain = reorder(cold, rank)
    assert cold_plain == (TARGET / 'decryption.txt').read_text().strip()
    print(f'Cold ink fixed rank {score(cold_plain, weights):.9f}; descriptive replay only')
    for label in ('6697', '627'):
        control = (HERE / f'{label}.control.txt').read_text().strip()
        output = reorder(control, rank)
        assert output == (HERE / f'{label}.x41.txt').read_text().strip()
        print(f'Different-prefix {label}: {score(output, weights):.9f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path, help='path to the offline rebuilt model table')
    run(parser.parse_args().table)
