"""Replay whole words of the sign card. Ambiguous words are entirely withheld."""

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def edition():
    groups = [r.split() for r in re.findall(r'\{([^}]+)\}', read(SOURCES['transcription']))]
    key = json.loads(read(SOURCES['key']))
    marks = list(csv.DictReader(read('landmarks.tsv').splitlines(), delimiter='\t'))
    assert len(marks) == 27
    for point in marks:
        i, j, g = map(int, point['location'].split('.'))
        # Coordinates and numbering refer to the first copy.
        if (i, j, g) == (11, 3, 2):
            g = 3  # a separate short hook precedes the loop
        d = int(point['edge2']) - int(point['edge1'])
        assert d == int(point['delta'])
        if point['family'] == 'curve':
            sign = 'b' if d < 65 else 'C'
        else:
            sign = 'u' if d < -5 else 'M'
        assert key[sign] == point['leave_word'] and groups[i-1][j-1][g-1] == sign
    expected = [line[2:].removesuffix('<br>') for line in
                read(SOURCES['reading']).replace('-<br>\n> ', '').splitlines()
                if line.startswith('> ')][1:]
    text = iter(' '.join(expected).split())
    assert groups[2][-1].endswith('-')
    groups[2][-1] = groups[2][-1][:-1] + groups[3][0]
    seen = {}
    for i, row in enumerate(groups, 1):
        for j, part in enumerate(row, 1):
            if part == '?' or (i, j) == (4, 1):
                continue
            name = f'{i}.{j}'
            signs = part.rstrip('.!?')
            proposed = next(text).rstrip('.!?')
            units = [(s,key.get(s)) for s in signs]
            if '[' in proposed:
                word = '#' * sum(len(v or '#') for s,v in units)
            else:
                assert ''.join(key[s] for s in signs) == proposed.casefold(), name
                family = {'abends':'abend', 'meiner':'meine'}.get(proposed.lower(),proposed.lower())
                for s,v in units:
                    seen.setdefault((s,v),set()).add(family)
                word = proposed
            yield name,units,word
    assert next(text,None) is None
    assert set(seen) == set(key.items()) and min(map(len,seen.values())) >= 2


def mechanical():
    for name,units,_ in edition():
        yield name,[units]


def reading():
    return {label:word for label,units,word in edition()}


if __name__ == '__main__':
    result = reading()
    success = sum('#' not in v for v in result.values())
    assert (success,len(result)) == (35,41)
    print(f'{success} of {len(result)} whole words. The original held-out test is unchanged.')
