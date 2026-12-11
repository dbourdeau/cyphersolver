"""Check the four July readings against the frozen transcriptions and 1925/project key."""
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE.parent / 'key/key_v1.tsv'
RUN = re.compile(r'(?:\d+\.)+(?!e\b)')


def check_hash(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'Transcription or key hash differs: {path.name}')


def check_text(path, expected):
    if path.read_bytes() != expected.encode('utf-8'):
        raise ValueError(f'Output differs: {path.name}')


check_hash(KEY, '4efc0bd898b4ed8ee0056868ef149b61e4832011d4f498382fa2e9ead805a1e6')
with KEY.open(encoding='utf-8') as source:
    key = {r['number']: r for r in csv.DictReader(source, delimiter='\t')}


def value(number, code_brackets):
    row = key.get(number)
    if row is None:
        return '[' + number + ']'
    if row['kind'] == 'code':
        return code_brackets[0] + row['value'] + code_brackets[1]
    return row['value']


sample = HERE / '10/frozen.tsv'
check_hash(sample, '080d64388d505497fab3b3de177e6e812a39737db34a03f9aacef92c738ff6f3')
with sample.open(encoding='utf-8') as source:
    rows = list(csv.DictReader(source, delimiter='\t'))
lines = []
for row in rows:
    reading = ''.join(value(n, '[]') for n in row['groups'].split())
    lines.append(f"{row['folio']} {row['context']} · {reading}\n")
check_text(HERE / '10/strict.txt', ''.join(lines))
check_text(HERE / '10/groups-only.txt', ''.join(r['groups']+'\n' for r in rows))
print(f'10 July: {len(rows)} selected runs match')

frozen = {}
for line in (HERE / 'FROZEN_SHA256').read_text().splitlines():
    digest, name = line.split()
    if name in frozen:
        raise ValueError(f'Duplicate page in manifest: {name}')
    frozen[name] = digest
pages = sorted(HERE.glob('*_frozen.txt'))
if {p.name for p in pages} != set(frozen):
    raise ValueError('Frozen pages differ from manifest')

groups = {'18': [], '19-1': [], '19-2': []}
for page in pages:
    check_hash(page, frozen[page.name])
    letter = '18' if page.name[:4] <= '0215' else '19-1' if page.name[:4] <= '0221' else '19-2'
    output = []
    for line in page.read_text().splitlines():
        numbers = [number for run in RUN.findall(line) for number in re.findall(r'\d+', run)]
        if numbers:
            groups[letter].append(' '.join(numbers)+'\n')
        output.append(RUN.sub(lambda m: ''.join(value(n, '<>') for n in re.findall(r'\d+', m[0])), line)+'\n')
    check_text(HERE / page.name.replace('_frozen', '_decode'), ''.join(output))
for letter, rows in groups.items():
    check_text(HERE / letter / 'groups-only.txt', ''.join(rows))
print(f'18–19 July: {len(pages)} pages match the original hashes and raw outputs. All four measured group files match.')
