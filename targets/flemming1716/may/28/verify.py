"""Check the first and revised transcriptions; optionally rerun the frozen French control."""
import csv
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent.parent

def read_rows(name):
    with (HERE / name).open(encoding='utf-8') as source:
        return list(csv.DictReader(source, delimiter='\t'))

def decode(groups, table):
    result = []
    for token in groups:
        number = token.strip('[]').split('|')[0]
        row = table.get(number)
        if row is None:
            result.append('[' + number + ']')
        elif row['kind'] == 'code':
            result.append('[' + row['value'] + ']')
        else:
            result.append(row['value'])
    return ''.join(result)

def count(rows):
    return sum(len(row['groups'].split()) for row in rows)

def rerun_controls(lexicon):
    # The original scorer resolves its dictionary relative to its own file.
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        replay = root / 'output/letter/verify.py'
        copies = {
            replay: HERE / 'original-replay.py.txt',
            replay.parent / 'IMAGE.tsv': HERE / 'IMAGE.tsv',
            root / 'output/flemming1716_package_2026-12-06/wt-flemming1716/targets/flemming1716/key/key_v1.tsv': TARGET / 'key/key_v1.tsv',
            root / 'output/new_targets_2026-12-03/manteuffel1716/scripts/score.py': TARGET / 'verification/r1_2026-12-05/scripts/score.py',
            root / 'sources/raw/new_targets_2026-12-03_main/lexicon/fr_words.json': lexicon,
        }
        for destination, source in copies.items():
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        result = subprocess.check_output([sys.executable, '-I', replay])
        assert result == (HERE / 'STRICT.txt').read_bytes()
        print(result.decode().split('All groups:')[1].strip())

def main():
    for line in (HERE / 'BEFORE_KEY.sha256').read_text().splitlines():
        digest, name = line.split()
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    with (TARGET / 'key/key_v1.tsv').open() as source:
        table = {r['number']:r for r in csv.DictReader(source, delimiter='\t')}
    initial = read_rows('IMAGE.tsv')
    revised = read_rows('REVIEWED.tsv')
    assert (count(initial), count(revised)) == (219, 218)
    first = {}
    for row in initial:
        first.setdefault(row['run'], []).extend(row['groups'].split())
    raw = (HERE / 'STRICT.txt').read_text().split('All groups:')[0].splitlines()
    assert raw == ['\t'.join([run, str(len(tokens)), decode(tokens,table)]) for run,tokens in first.items()]
    output = read_rows('reviewed-decode.tsv')
    assert len(output) == len(revised)
    for row, expected in zip(revised, output):
        assert all(row[k] == expected[k] for k in ('page','line','run'))
        groups = row['groups'].split()
        assert str(len(groups)) == expected['groups']
        assert decode(groups,table) == expected['literal']
    assert [r['groups'] for r in revised] == (HERE/'groups-only.txt').read_text().splitlines()
    print('28 May: 219 initial positions, 218 reviewed groups. Both literal outputs reproduce.')
    if len(sys.argv) == 2:
        rerun_controls(Path(sys.argv[1]))
    elif len(sys.argv) != 1:
        raise SystemExit('usage: verify.py [fr_words.json]')

if __name__ == '__main__':
    main()
