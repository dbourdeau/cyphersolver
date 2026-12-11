"""Replay the Series G square and check every counted span. Use --write to refresh tables."""
import csv
import json
import re
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parent
KEY = json.loads((TARGET / 'frozen/key.json').read_text())
ALPHABET = KEY['alphabet']
WIDTH = KEY['width']
assert len(set(ALPHABET)) == len(ALPHABET) == WIDTH

def triplet(code):
    if not code.isdigit() or not 1 <= int(code) <= WIDTH**2:
        return '#'
    row, column = divmod(int(code) - KEY['origin'], WIDTH)
    return ALPHABET[row] + ALPHABET[column]

def field(group):
    if len(group) != 6:
        return '#'
    return triplet(group[:3]) + triplet(group[3:])

def rows(doc):
    page = None
    row = 0
    for line in (TARGET / 'frozen' / f'{doc}.txt').read_text().splitlines():
        if line.startswith('#'):
            match = re.match(r'# (?:Page |p)(\d+)', line)
            if match:
                page, row = int(match[1]), 0
        elif line.strip():
            row += 1
            yield page, row, line.split()

def edition(doc):
    lines = ['page\trow\tgroups\tliteral']
    streams = {}
    body = ''
    for page, row, groups in rows(doc):
        literal = ''.join(field(g) for g in groups)
        lines.append(f'{page}\t{row}\t{" ".join(groups)}\t{literal}')
        if doc == 6960 and page == 81 and row <= 7:
            continue
        if doc == 6962 and page == 106 and row <= 2:
            continue
        streams[str(page)] = streams.get(str(page), '') + literal
        body += literal
    streams['body'] = body
    return streams, '\n'.join(lines) + '\n'

def check_words(path, streams):
    occupied = set()
    count = 0
    with path.open() as handle:
        for record in csv.DictReader(handle, delimiter='\t'):
            stream = record['stream']
            start, end = int(record['start']), int(record['end'])
            assert streams[stream][start:end] == record['word'], record
            positions = {(stream, i) for i in range(start, end)}
            assert positions and occupied.isdisjoint(positions), record
            occupied.update(positions)
            count += 1
    return count

def main():
    blind = json.loads((TARGET / 'evidence/blind_6959.json').read_text())
    groups = [g for _, _, line in rows(6959) for g in line]
    assert groups[:110] == blind['p71_all_110_groups']
    assert groups[110:135] == blind['p72_first_25_groups']
    assert groups[-25:] == blind['p73_last_25_groups']
    print('6959 independent transcription: 160/160 groups')
    for name in ['anchors', 'holdout']:
        with (TARGET / 'evidence' / f'{name}.tsv').open() as handle:
            checks = [r for r in csv.DictReader(handle, delimiter='\t')
                      if 'calibration' not in r['source']]
        assert all(triplet(r['code']) == r['plaintext'] for r in checks)
        print('32/ch', name, len(checks), 'exact')
    for doc in [6959, 6960, 6962, 6963]:
        streams, alignment = edition(doc)
        folder = TARGET / 'telegrams' / str(doc)
        path = folder / 'decryption.tsv'
        if '--write' in sys.argv:
            path.write_text(alignment)
        assert alignment == path.read_text()
        count = check_words(folder / 'strict_words.tsv', streams)
        last = {6959:'73', 6960:'82', 6962:'110', 6963:'120'}[doc]
        passage = streams[last]
        if doc == 6963:
            passage = ''.join(field(g) for _, n, row in rows(doc) if n >= 7 for g in row)
        phrase = {6959:'прошусрочнагоответапорадио', 6960:'последнимценам',
                  6962:'червоннагоказачестваимени', 6963:'одинпятьзпткоемупрошусделать'}[doc]
        assert phrase in passage
        print(doc, count, 'exact lexical tokens;', 'reserve contains', phrase)

if __name__ == '__main__':
    main()
