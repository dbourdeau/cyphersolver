"""Regenerate the score table and both seeded fitting runs for Warsaw 6910."""
import argparse
from array import array
from collections import defaultdict
import csv
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = {letter: i for i, letter in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ?')}
INPUTS = {'6910ink': 'ciphertext.txt', '6910norm': 'evidence/normalized-wire.txt'}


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
        subprocess.run([str(work / 'fit'), str(workers), 'marginal.bin'], cwd=work, stdin=jobs, stdout=output, check=True)
    with (work / (stem + '.tsv')).open(newline='') as fresh, (HERE / (stem + '.tsv')).open(newline='') as archived:
        new = sorted(csv.reader(fresh, delimiter='\t'))
        old = sorted(csv.reader(archived, delimiter='\t'))
    assert new == old, (stem, 'saved and regenerated trial rows differ')
    raw = defaultdict(list)
    controls = defaultdict(list)
    for name, trial, width, saved, key, projection in old:
        assert name in INPUTS and len(key.split(',')) == int(width)
        calculated = objective(projection, table)
        assert isclose(calculated, float(saved), rel_tol=5.1e-6, abs_tol=5.1e-8), (stem, name, trial, width)
        (raw if trial == '0' else controls)[name].append((calculated, int(width), int(trial)))
    for name in INPUTS:
        observed, width, _ = max(raw[name])
        null, null_width, null_trial = max(controls[name])
        assert width == 13
        print(f'{stem} {name}: {len(raw[name]) + len(controls[name])} exact trial rows; '
              f'original {observed:.8f} at width 13; best shuffle {null:.8f} at width {null_width}, '
              f'trial {null_trial} among {len(controls[name])}')


def verify_offsets(table):
    wire = (TARGET / INPUTS['6910ink']).read_text(encoding='ascii').strip()
    key = json.loads((TARGET / 'key.json').read_text())['wire_block_for_each_plain_column_zero_based']
    ordered = sorted(range(len(wire) + 1), key=lambda p: key[p % len(key)])
    ranked = []
    with (HERE / '6910offset.tsv').open(encoding='ascii', newline='') as source:
        for i, (saved_score, offset, expected) in enumerate(csv.reader(source, delimiter='\t')):
            assert int(offset) == i
            placed = wire[:i] + '?' + wire[i:]
            projected = [''] * len(placed)
            for position, letter in zip(ordered, placed):
                projected[position] = letter
            projection = ''.join(projected)
            score = objective(projection, table)
            assert projection == expected and isclose(score, float(saved_score), abs_tol=1e-12)
            ranked.append((score, i + 1, projection.index('?') + 1))
    assert len(ranked) == len(wire) + 1
    best, runner_up = sorted(ranked, reverse=True)[:2]
    assert best[1:] == (48, 92) and runner_up[1:] == (49, 105)
    print(f'Offset audit: {len(ranked)} projections and scores exact. Top wire positions {best[1]} ({best[0]:.8f}) '
          f'and {runner_up[1]} ({runner_up[0]:.8f}).')


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('repo', type=Path, help='DB tree with the verified corpus files')
    cli.add_argument('work', type=Path, help='new folder for generated files')
    cli.add_argument('--workers', type=int, default=4)
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    (work / 'streams').mkdir()
    for seed_name, path in INPUTS.items():
        (work / 'streams' / (seed_name + '.txt')).write_bytes((TARGET / path).read_bytes())
    check_hashes(HERE / 'source-hashes.txt', repo)
    check_hashes(HERE / 'fit-input-hashes.txt', TARGET)
    subprocess.run([sys.executable, '-B', str(HERE / 'model.py'), str(repo), str(work / 'marginal.bin')], check=True)
    check_hashes(HERE / 'model-hash.txt', work)
    subprocess.run(['clang++', '-O3', '-std=c++17', '-march=native', str(HERE / 'fit.cpp'),
                    '-o', str(work / 'fit')], check=True)
    table = array('f')
    table.frombytes((work / 'marginal.bin').read_bytes())
    assert len(table) == 27**4
    for stem in ('short', 'shortlist'):
        fit(stem, work, args.workers, table)
    verify_offsets(table)


if __name__ == '__main__':
    main()
