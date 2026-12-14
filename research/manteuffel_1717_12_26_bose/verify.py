"""Compare the unchanged Saxon letter table with the second office extract."""
import difflib
from pathlib import Path
import random
import re
import runpy
import unicodedata

HERE = Path(__file__).resolve().parent
source = runpy.run_path(str(HERE / 'TABLE_FROZEN.txt'))
letters = source['TABLE']
words = source['SMALL'] | source['CODES']
digits = {}
for row in (HERE / 'DIGITS.txt').read_text().splitlines():
    if row.startswith('#'):
        continue
    label, *values = row.split()
    digits[label] = [int(v.rstrip('?')) for v in values]

def norm(s):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFKD', s.lower()))

def decode(groups, table):
    return ''.join(norm(table[n]) if n in table else '|' for n in groups)

groups = [n for line, nums in digits.items() if line.startswith('C') for n in nums]
office = norm((HERE / 'OFFICE_C.txt').read_text())
def match(s):
    hit = difflib.SequenceMatcher(None, s, office, autojunk=False).find_longest_match()
    return s[hit.a:hit.a+hit.size]

observed = match(decode(groups, letters | words))
rng = random.Random(17171226)
controls = []
for i in range(1000):
    labels = list(letters.values())
    rng.shuffle(labels)
    controls.append(len(match(decode(groups, dict(zip(letters, labels)) | words))))
print(f'{len(groups)} active groups in C. Longest literal match {len(observed)}: {observed}; maximum of {len(controls)} shuffled tables {max(controls)}. Pass: {len(observed) >= 12 and len(observed)>max(controls)}.')
for part in 'ABCX':
    vals = [n for line, nums in digits.items() if line.startswith(part) for n in nums]
    print(part,len(vals), ''.join((letters|words).get(n, f'[{n}]') for n in vals))
