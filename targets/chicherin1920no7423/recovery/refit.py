"""Build the corpus model, rerun the saved searches and score the layout alternatives."""

import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha256
from math import isclose
from pathlib import Path
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
JOBS = [
    ('next6886', 'fit', 48), ('edited', 'fit', 10),
    ('follow2', 'variable', 60), ('v3', 'variable', 70), ('6888v', 'variable', 40),
]
ALPHABET = {letter: i for i, letter in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ?')}


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding='ascii').splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def objective(projection, weights):
    state = 27**3 - 1
    total = 0.0
    for letter in projection:
        index = state * 27 + ALPHABET[letter]
        total += weights[index]
        state = index % 27**3
    return total / len(projection)


def decode(wire, ranks):
    columns = [''] * len(ranks)
    height, extra = divmod(len(wire), len(ranks))
    offset = 0
    for column in sorted(range(len(ranks)), key=ranks.__getitem__):
        stop = offset + height + (column < extra)
        columns[column] = wire[offset:stop]
        offset = stop
    return ''.join(column[row] for row in range(height + bool(extra)) for column in columns if row < len(column))


def rows(path):
    with path.open(encoding='ascii', newline='') as handle:
        return list(csv.reader(handle, delimiter='\t'))


def fit(stem, program, count, work, workers, weights):
    jobs_path = HERE / f'{stem}.jobs'
    specs = {parts[0]: [int(x) for x in parts[1:]] for parts in map(str.split, jobs_path.read_text().splitlines())}
    streams = {name: (HERE / 'streams' / f'{name}.txt').read_text().strip() for name in specs}
    output = work / f'{stem}.tsv'
    with jobs_path.open('rb') as jobs, output.open('wb') as handle:
        subprocess.run([str(work / program), str(workers), str(work / 'marginal.bin')],
                       stdin=jobs, stdout=handle, cwd=work, check=True)
    fresh = sorted(rows(output))
    saved = sorted(rows(HERE / f'{stem}.tsv'))
    assert fresh == saved and len(saved) == count, stem
    expected = {(name, w, t) for name, (lo, hi, last, *_) in specs.items()
                for w in range(lo, hi + 1) for t in range(last + 1)}
    assert {(r[0], int(r[2]), int(r[1])) for r in saved} == expected
    observed, null = [], []
    for name, trial, width, score, key, projection, *pivot in saved:
        source = streams[name]
        width = int(width)
        ranks = [int(x) for x in key.split(',')]
        assert sorted(ranks) == list(range(width))
        expanded = ''.join(projection[c::width] for c in sorted(range(width), key=ranks.__getitem__))
        raw = expanded
        if program == 'variable':
            gap = specs[name][-1]
            off, = map(int, pivot)
            assert off % 5 == 0 and 0 <= off <= len(source)
            assert expanded[off:off + gap] == '?' * gap
            raw = expanded[:off] + expanded[off + gap:]
        assert Counter(raw) == Counter(source)
        assert [i for i, x in enumerate(raw) if x == '?'] == [i for i, x in enumerate(source) if x == '?']
        calculated = objective(projection, weights)
        assert isclose(calculated, float(score), rel_tol=5.1e-6, abs_tol=5.1e-8)
        if trial == '0':
            assert raw == source
            observed.append((calculated, name, width))
        else:
            null.append((calculated, name, width))
    best, strongest_null = max(observed), max(null)
    print(f'{stem}: {count} identical trial rows; observed {best[0]:.9f} ({best[1]}, width {best[2]}); '
          f'shuffle {strongest_null[0]:.9f} ({strongest_null[1]}, width {strongest_null[2]})', flush=True)


def check_offsets(weights):
    ranks = [int(x) for x in (HERE.parent / 'evidence/original-ranks.txt').read_text().strip().split(',')]
    normalized = (HERE / 'streams/6888try1.txt').read_text().strip()
    all_offsets = rows(HERE / 'offsets.tsv')
    assert len(all_offsets) == len(normalized) + 1
    assert {int(row[0]) for row in all_offsets} == set(range(len(normalized) + 1))
    scores = {}
    projections = []
    for offset, saved_score, projection in all_offsets:
        offset = int(offset)
        assert decode(normalized[:offset] + '?' * 5 + normalized[offset:], ranks) == projection
        calculated = objective(projection, weights)
        assert isclose(calculated, float(saved_score), rel_tol=0, abs_tol=5.1e-9)
        scores[offset] = calculated
        projections.append((calculated, offset, projection))
    ranked = sorted(projections, reverse=True)
    best = [row for row in ranked if row[0] == ranked[0][0]]
    assert sorted(row[1] for row in best) == [398, 399, 400]
    assert len({row[2] for row in best}) == 1
    group_scores = [row for row in ranked if row[1] % 5 == 0]
    assert len(group_scores) == 96
    assert [row[1] for row in group_scores[:5]] == [400, 395, 405, 410, 390]
    assert sum(len(set(chars)) == 1 for chars in zip(*(row[2] for row in ranked[:5]))) == 476
    selected = ', '.join(f'{offset} ({score:.9f})' for score, offset, _ in group_scores[:5])
    no_gap = objective(decode(normalized, ranks), weights)
    assert isclose(no_gap, -0.195818762, rel_tol=0, abs_tol=5.1e-10)
    print(f'offsets: {len(scores)} checked, including 96 group boundaries. Top five group boundaries: {selected}.')
    print('Unrestricted offsets 398, 399 and 400 give the identical top projection.')
    print(f'Same key with no five-cell band: {no_gap:.9f}.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('repo', type=Path, help='DB tree containing the original training inputs')
    parser.add_argument('work', type=Path, help='new directory for generated files')
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    shutil.copytree(HERE / 'streams', work / 'streams')
    check_hashes(HERE / 'source-hashes.txt', repo)
    subprocess.run([sys.executable, '-IB', str(HERE / 'model.py'), str(repo), str(work / 'marginal.bin')], check=True)
    check_hashes(HERE / 'model-hash.txt', work)
    for program in ('fit', 'variable'):
        subprocess.run(['clang++', '-O3', '-std=c++17', '-march=native', str(HERE / f'{program}.cpp'),
                        '-o', str(work / program)], check=True)
    weights = array('f')
    weights.frombytes((work / 'marginal.bin').read_bytes())
    assert len(weights) == 27**4
    for stem, program, count in JOBS:
        fit(stem, program, count, work, args.workers, weights)
    check_offsets(weights)


if __name__ == '__main__':
    main()
