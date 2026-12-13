"""Regenerate the offline model, initial failed screen and fixed-order controls."""

from hashlib import sha256
from math import isclose
from pathlib import Path
import argparse
import csv
import os
import subprocess
import sys

from round41 import load_table, score

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent


def verify_inputs(repo):
    for line in (HERE / 'source-hashes.txt').read_text().splitlines():
        digest, relative = line.split(maxsplit=1)
        actual = sha256((repo / relative).read_bytes()).hexdigest()
        assert actual == digest, (relative, digest, actual)


def rows(path):
    with path.open(newline='') as source:
        return sorted(csv.reader(source, delimiter='\t'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path, help='local DB tree with the hashed model inputs')
    parser.add_argument('work', type=Path, help='new folder for all generated data')
    parser.add_argument('--workers', type=int, default=3)
    opts = parser.parse_args()
    repo, work = opts.repo.resolve(), opts.work.resolve()
    assert opts.workers > 0
    verify_inputs(repo)
    work.mkdir()
    stream_dir = work / 'streams'
    stream_dir.mkdir()
    (stream_dir / '6718ink.txt').write_bytes((TARGET / 'evidence/first/6718.txt').read_bytes())
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', GIT_NO_LAZY_FETCH='1')
    model_path = work / 'marginal.bin'
    subprocess.run([sys.executable, '-B', str(HERE / 'model.py'), str(repo), str(model_path)], env=env, check=True)
    table = load_table(model_path)
    binary = work / 'fit'
    subprocess.run(['clang++', '-O3', '-std=c++17', '-march=native', str(HERE / 'fit.cpp'), '-o', str(binary)], check=True)
    fresh = work / 'next6718.tsv'
    with (HERE / 'next6718.jobs').open('rb') as instructions, fresh.open('wb') as output:
        subprocess.run([str(binary), str(opts.workers), str(model_path)], cwd=work,
                       stdin=instructions, stdout=output, check=True)
    archive = rows(HERE / 'next6718.tsv')
    assert rows(fresh) == archive and len(archive) == 48
    observations = {}
    for name, trial, width, archived, key, projection in archive:
        assert name == '6718ink' and len(key.split(',')) == int(width)
        actual = score(projection, table)
        assert isclose(actual, float(archived), rel_tol=5.1e-6, abs_tol=5.1e-8)
        observations[int(trial), int(width)] = actual
    assert set(observations) == {(trial, width) for trial in range(2) for width in range(11, 35)}
    win = [max((v, w) for (trial, w), v in observations.items() if trial == t) for t in (0, 1)]
    print(f'Initial width screen: 48 archived rows exactly regenerated; best original {win[0][0]:.9f} at '
          f'width {win[0][1]}; best shuffled input {win[1][0]:.9f} at width {win[1][1]}', flush=True)
    print(f'Paired width 25 scores: {observations[0,25]:.9f} versus {observations[1,25]:.9f}', flush=True)
    subprocess.run([sys.executable, '-IB', str(HERE / 'round41.py'), str(model_path)], check=True)


if __name__ == '__main__':
    main()
