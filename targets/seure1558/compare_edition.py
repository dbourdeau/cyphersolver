"""Compare the public edition's row labels with the repository transcription.

Usage: python compare_edition.py /path/to/decryption.html
No network access or redistribution of scans required.
"""
import hashlib
import re
import sys
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
page = Path(sys.argv[1]).read_bytes()
print('sha256', hashlib.sha256(page).hexdigest())
online = {}
for name, body in re.findall(r'<figure class="row-example" id="row-([^"]+)">(.*?)</figure>',
                             page.decode('utf8'), re.S):
    assert name not in online
    online[name] = re.findall(r'<title>([^<]+) · ([^<]+) = ([^<]+)</title>', unescape(body))

local = {}
source = (ROOT / 'KEY_AND_DECRYPTION.txt').read_text(encoding='utf8')
for chunk in source.split('\nDECRYPTION\n')[1].split('\n\n'):
    lines = chunk.strip().splitlines()
    if len(lines) == 3 and '|' in lines[1]:
        local[lines[0]] = list(zip(lines[1].split('|'), lines[2].split('|'), strict=True))

assert list(online) == list(local) and len(local) == 397
table = ['row\tslot\toccurrence\tlocal_sign\tlocal_output\tedition_sign\tedition_label']
positions = []
for row, original in local.items():
    for slot, ((sign, value), (occ, label, raw)) in enumerate(
            zip(original, online[row], strict=True), 1):
        positions.append((row, slot, sign, value))
        if sign.startswith('?'):
            assert sign[1:] == occ
            if label != '?' and not label.startswith('UNK_'):
                table.append('\t'.join([row, str(slot), occ, sign, value, label, raw]))
        else:
            assert sign == label, (row, slot, sign, label)

assert len(positions) == 9405
effects = Counter()
for i, (row, slot, sign, value) in enumerate(positions):
    if sign == 'tri':
        assert i and positions[i-1][0][:2] == row[:2] and positions[i-1][3] == '∅'
    if sign == 'P':
        effects['cancelled' if positions[i+1][2] == 'tri' else value] += 1
print('P', effects)
print('New labels for placeholders', len(table) - 1)
(ROOT / 'edition_labels.tsv').write_text('\n'.join(table) + '\n', encoding='utf8')
