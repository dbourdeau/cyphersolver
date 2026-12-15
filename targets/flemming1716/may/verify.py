"""Replay the 27 May dispatch. An optional local fr_words.json also replays the opening score."""
import csv
import hashlib
import random
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE.parent / 'key/key_v1.tsv'
PAGES = ('0066R', '0067L', '0067R', '0068L', '0068R', '0069L')


def rows(path):
    with path.open(encoding='utf-8') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def check_digest(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Hash mismatch: {path}')


def check_file(path, value):
    if path.read_bytes() != value.encode('utf-8'):
        raise ValueError(f'Replay differs: {path}')


def check_inputs():
    for manifest in (HERE/'BEFORE_IMAGES.sha256', HERE/'first/FROZEN.sha256', HERE/'review/BLIND.sha256'):
        for line in manifest.read_text().splitlines():
            digest, original = line.split(None, 1)
            name = Path(original).name
            path = KEY if name == KEY.name else manifest.parent / name
            check_digest(path, digest)


def read_values():
    return {r['number']: r for r in rows(KEY)}


def letters(groups, key):
    result = []
    for group in groups:
        if group.startswith('['):
            result.append('[?]')
        elif group not in key:
            result.append(f'[{group}]')
        else:
            row = key[group]
            result.append('<' + row['value'] + '>' if row['kind'] == 'code' else row['value'])
    return ''.join(result)


def replay_pages(key, changes):
    output, measured = [], []
    applied = set()
    for page in PAGES:
        output.extend(['', page])
        signs = []
        for line_number, line in enumerate((HERE/'first'/f'{page}.txt').read_text().splitlines(), 1):
            if line.startswith(('#', '@')):
                output.append(line)
                continue
            groups = line.split()
            for i, group in enumerate(groups):
                position = (page, line_number, i + 1)
                if position in changes:
                    first, revised = changes[position]
                    if first != group:
                        raise ValueError(f'Wrong correction anchor: {position}')
                    groups[i] = revised
                    applied.add(position)
            measured.append(' '.join(groups))
            signs.extend(groups)
            output.append(letters(groups, key))
        uncertain = sum(n.startswith('[') for n in signs)
        unknown = sum(n.isdigit() and n not in key for n in signs)
        output.append(f'{len(signs)} groups; {uncertain} uncertain; {unknown} definite groups missing in key')
    if applied != changes.keys():
        raise ValueError('Unapplied correction')
    return '\n'.join(output) + '\n', measured


def read_changes():
    data = rows(HERE/'review/changes.tsv')
    changes = {(r['page'], int(r['line']), int(r['position'])): (r['first'], r['revised']) for r in data}
    if len(changes) != 8 or sum(old.startswith('[') for old, _ in changes.values()) != 6:
        raise ValueError('Expected six settled groups and two further corrections')
    return changes


def score_opening(lexicon, sample, key):
    check_digest(lexicon, '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d')
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        script = root / 'output/new_targets_2026-12-03/manteuffel1716/scripts/score.py'
        script.parent.mkdir(parents=True)
        shutil.copyfile(HERE.parent/'verification/r1_2026-12-05/scripts/score.py', script)
        words = root / 'sources/raw/new_targets_2026-12-03_main/lexicon/fr_words.json'
        words.parent.mkdir(parents=True)
        shutil.copyfile(lexicon, words)
        scorer = runpy.run_path(str(script))['score']

    runs = {}
    for row in sample:
        runs.setdefault(row['run'], []).extend(row['groups'].split())

    def score(mapping):
        segments = []
        for signs in runs.values():
            text = ''
            for group in signs:
                if group in mapping:
                    text += mapping[group]
                elif text:
                    segments.append(text)
                    text = ''
            if text:
                segments.append(text)
        return scorer(segments)

    nums = sorted((n for n, row in key.items() if row['kind'] != 'code'), key=int)
    mapping = {n: key[n]['value'] for n in nums}
    observed, covered, total = score(mapping)
    controls = []
    rng = random.Random(1716)
    for _ in range(1000):
        perm = list(mapping.values())
        rng.shuffle(perm)
        controls.append(score(dict(zip(nums, perm)))[0])
    report = (f'Sampled numeric signs: {sum(map(len, runs.values()))}\n'
              f'Strict dictionary word cover: {covered}/{total} = {observed:.4f}\n'
              f'1000 shuffled keys, seed 1716: median {sorted(controls)[500]:.4f}, maximum {max(controls):.4f}, '
              f'counts at or above observed {sum(s >= observed for s in controls)}\n')
    check_file(HERE/'SCORE.txt', report)
    print(report, end='')


def main():
    check_inputs()
    key = read_values()
    sample = rows(HERE/'SAMPLE.tsv')
    groups = [r['groups'] for r in sample]
    strict = ['\t'.join([r['run'], r['line'], str(len(r['groups'].split())), letters(r['groups'].split(), key)]) for r in sample]
    check_file(HERE/'STRICT.tsv', '\n'.join(strict)+'\n')
    original, _ = replay_pages(key, {})
    check_file(HERE/'first/RAW.txt', original)
    revised, continuation = replay_pages(key, read_changes())
    check_file(HERE/'review/RAW.txt', revised)
    groups.extend(continuation)
    check_file(HERE/'groups-only.txt', '\n'.join(groups)+'\n')
    if sum(len(line.split()) for line in groups) != 511:
        raise ValueError('Expected 511 cipher groups')
    print('27 May: 90 opening and 421 continuation groups match; first and revised text match.')
    print('12 continuation flags: 6 resolved, 6 retained; 2 additional corrections.')
    if len(sys.argv) == 2:
        score_opening(Path(sys.argv[1]), sample, key)
    elif len(sys.argv) > 2:
        raise SystemExit('usage: verify.py [fr_words.json]')


if __name__ == '__main__':
    main()
