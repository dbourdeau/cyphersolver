"""Regenerate the model, width screen and selected-width shuffled controls."""
import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha256
from math import isclose
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = {letter: i for i, letter in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ?')}


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding='ascii').splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def objective(projection, table):
    state = 27**3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + ALPHABET[glyph]
        total += table[index]
        state = index % 27**3
    return total / len(projection)


def fit(stem, work, workers, table):
    with (HERE / (stem + '.jobs')).open('rb') as jobs, (work / (stem + '.tsv')).open('wb') as output:
        subprocess.run([str(work / 'fit'), str(workers), str(work / 'marginal.bin')], cwd=work,
                       stdin=jobs, stdout=output, check=True)
    with (work / (stem + '.tsv')).open(newline='') as fresh, (HERE / (stem + '.tsv')).open(newline='') as archived:
        new = sorted(csv.reader(fresh, delimiter='\t'))
        old = sorted(csv.reader(archived, delimiter='\t'))
    assert new == old, (stem, 'saved and regenerated trial rows differ')
    wire = (TARGET / 'ciphertext.txt').read_text(encoding='ascii').strip()
    letters = Counter(wire)
    raw, controls = [], []
    for name, trial, width, saved, key, projection in old:
        width = int(width)
        ranks = [int(value) for value in key.split(',')]
        assert name == '6699ink' and sorted(ranks) == list(range(width))
        block_order = sorted(range(width), key=ranks.__getitem__)
        inverted = ''.join(projection[column::width] for column in block_order)
        assert Counter(inverted) == letters
        if trial == '0':
            assert inverted == wire
        calculated = objective(projection, table)
        assert isclose(calculated, float(saved), rel_tol=5.1e-6, abs_tol=5.1e-8), (stem, trial, width, saved, calculated)
        (raw if trial == '0' else controls).append((calculated, width, int(trial)))
    best, null = max(raw), max(controls)
    assert best[1] == 33
    print(f'{stem}: {len(new)} identical trial rows; top original {best[0]:.8f} at width {best[1]}; '
          f'top shuffle {null[0]:.8f} at width {null[1]} among {len(controls)}')


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('repo', type=Path, help='DB repository tree containing the frozen corpus references')
    cli.add_argument('work', type=Path, help='new folder for generated files')
    cli.add_argument('--workers', type=int, default=4)
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    (work / 'streams').mkdir()
    (work / 'streams' / '6699ink.txt').write_bytes((TARGET / 'ciphertext.txt').read_bytes())
    check_hashes(HERE / 'source-hashes.txt', repo)
    subprocess.run([sys.executable, '-B', str(HERE / 'model.py'), str(repo), str(work / 'marginal.bin')], check=True)
    check_hashes(HERE / 'model-hash.txt', work)
    subprocess.run(['clang++', '-O3', '-std=c++17', '-march=native', str(HERE / 'fit.cpp'),
                    '-o', str(work / 'fit')], check=True)
    table = array('f')
    table.frombytes((work / 'marginal.bin').read_bytes())
    assert len(table) == 27**4
    for stem in ('next6699', 'large'):
        fit(stem, work, args.workers, table)


if __name__ == '__main__':
    main()
