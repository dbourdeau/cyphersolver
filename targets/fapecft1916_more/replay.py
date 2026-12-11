"""Replay the published transcriptions with the supplied key tables."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'replay_config.json').read_text(encoding='utf-8'))


def replay(ident, key_name, continuous=False):
    key = json.loads((ROOT / 'keys' / f'{key_name}.json').read_text(encoding='utf-8'))
    rows = (ROOT / f'transcription_{ident}.txt').read_text(encoding='utf-8').splitlines()
    starts = {37: {}, 38: {3: 0, 9: 3, 10: 1}, 39: {0: 1, 3: 3}}
    output = []
    page = row = phase = 0
    for line in rows:
        if line.startswith('# PDF p. '):
            page, row = int(line.split()[-1]), 0
            output.append(line)
            continue
        if not line:
            output.append('')
            if ident == '5761':
                phase = 0
            continue
        groups = line.split()
        if key_name == 'marte':
            if ident == '5661' and not continuous:
                phase = starts[page].get(row, phase)
            base, alphabet, offsets = key['base'], key['alphabet'], key['offsets']
            plain = [alphabet[(int(group.replace('-', '')) - base - offsets[(phase + i) % len(offsets)]) % len(alphabet)]
                     if group.replace('-', '').isdecimal() else '?' for i, group in enumerate(groups)]
            phase = (phase + len(groups)) % len(offsets)
        elif ident in CONFIG['numeric']:
            plain = [key.get(g, '?') for g in groups]
        else:
            plain = [''.join(key.get(c, '?') for c in group) for group in groups]
        output.append(' '.join(plain))
        row += 1
    return '\n'.join(output) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare with the recorded decryption files')
    args = parser.parse_args()
    jobs = [(f'decryption_{i}.txt', i, k, False) for i, k in CONFIG['keys'].items()]
    jobs.extend([
        ('decryption_5661_continuous.txt', '5661', 'marte', True),
        ('decryption_5783_frozen.txt', '5783', 'castro_frozen', False),
        ('decryption_5785_frozen.txt', '5785', 'obregon_frozen', False),
    ])
    for name, ident, key, continuous in jobs:
        path = ROOT / name
        result = replay(ident, key, continuous)
        if args.check:
            if path.read_text(encoding='utf-8') != result:
                raise SystemExit(f'Replay differs from {name}')
        else:
            path.write_text(result, encoding='utf-8', newline='\n')
    print(f'{len(jobs)} literal replays {"match" if args.check else "written"}.')


if __name__ == '__main__':
    main()
