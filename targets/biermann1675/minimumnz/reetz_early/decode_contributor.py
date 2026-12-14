"""Apply a documented Reetz candidate key, preserving unknowns and clear anchors."""

from argparse import ArgumentParser
from pathlib import Path
import re


def rows(path):
    with path.open(encoding='utf-8') as source:
        return [line.rstrip('\n').split('\t', 1) for line in source
                if line.strip() and not line.startswith('#')]


def decode(key, transcription):
    for line, text in rows(transcription):
        values = []
        for token in re.findall(r'<[^>]*>|\S+', text):
            value = key.get(token.removesuffix('?'))
            if token.startswith('<'):
                value = token
            elif value is None:
                value = f'[{token}]'
            elif token.endswith('?'):
                value = f'{{?{value}}}'
            values.append(value)
        yield f'{line}\t' + ' '.join(values)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('transcription', type=Path)
    parser.add_argument('key', type=Path)
    args = parser.parse_args()
    print('\n'.join(decode(dict(rows(args.key)), args.transcription)))
