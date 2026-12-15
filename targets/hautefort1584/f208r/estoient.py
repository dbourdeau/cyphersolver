"""Compare the disputed interruption at 208r.12 with the same hand on 208r.8–9."""
import csv
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
key = json.loads((HERE.parent / 'key_hand2.json').read_text())
with (HERE / 'lines.tsv').open() as source:
    lines = {int(r['line']): r['signs'].split() for r in csv.DictReader(source, delimiter='\t')}

span = lines[12][3:12]
assert span[3] == 'overwritten'
control = lines[8][-1:] + lines[9][:5]
prefix = span[:3] + span[4:6]
assert prefix == control[:5] == '8 S q P ^'.split()
print(control, ''.join(key[s] for s in control))
with gzip.open(HERE.parents[2] / 'lang/lexicons/fr.json.gz') as f:
    lex = json.load(f)
left = ''.join(key[s] for s in span[:3])
right = ''.join(key[s] for s in span[4:])
for sign in ('J', 'O', None):
    word = left + (key[sign] if sign else '') + right
    print(sign, word, lex.get(word, 0))
matches = sorted(w for w in lex if w.startswith(left) and w.endswith(right)
                 and len(w) in (len(left+right), len(left+right)+1))
print(matches)
assert matches == ['estoient']

if len(sys.argv) == 2:
    from PIL import Image
    folder = Path(sys.argv[1])
    with Image.open(folder / '216.jpg') as page:
        assert page.size == (4821, 3401)
        sheet = Image.new('L', (620, 300), 255)
        for row, (x, y) in enumerate([(3120, 1626), (2225, 1665), (2225, 1915)]):
            sheet.paste(page.crop((x, y, x+615, y+97)), (0, row*100))
        sheet.save(folder / 'estoient.png')
