"""Apply only the collated alphabet. Preserve the line breaks of the photograph."""
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}


def load(name):
    return (HERE / name).read_text(encoding='utf8').splitlines()


def mechanical():
    key = {r['cipher']: r['plain'] for r in csv.DictReader(load('key.tsv'), delimiter='\t')}
    for i, row in enumerate(load('cipher.txt'), 1):
        yield str(i), [[(c, key.get(c)) for c in w] for w in row.split()]


def reading():
    return {str(i): row for i, row in enumerate(load('reading.txt'), 1)}


def literal():
    return '\n'.join(' '.join(''.join(v or '?' for c, v in w) for w in line)
                     for i, line in mechanical())+'\n'


if __name__ == '__main__':
    print(literal(), end='')
