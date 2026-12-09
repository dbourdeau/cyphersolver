"""Apply the documented 1678–1679 values to the 1673 f.2v transcription."""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import re
import sys
here = Path(__file__).resolve().parent
assert sha256((here/'frozen.tsv').read_bytes()).hexdigest() == 'ba563597fb309c777bbf49de77dedba1d50364b783554b5f91db138fc227640c'
with (here/'frozen.tsv').open() as f:
    key = {r['group']:r['value'] for r in DictReader(f, delimiter='\t')}
mode = sys.argv[1] if len(sys.argv) > 1 else 'upper'
assert mode in ('upper', 'lower', 'upper-rechecked', 'lower-rechecked')
lower = mode.startswith('lower')
if lower or mode.endswith('rechecked'):
    with (here/'april_anchors.tsv').open() as stream:
        for row in DictReader(stream, delimiter='\t'):
            key[row['group']] = row['value']
if mode.endswith('rechecked'):
    with (here/'later_anchors.tsv').open() as stream:
        for row in DictReader(stream, delimiter='\t'):
            key[row['group']] = row['value']
counts=Counter()
with (here/('lower.tsv' if lower else 'lines.tsv')).open() as f:
    for row in DictReader(f,delimiter='\t'):
        units = re.findall(r'<[^>]+>|\{[^}]+\}|\S+',row['units'])
        result=[]
        for i,u in enumerate(units):
            old = row['line']=='9' and i >= len(units)-7
            if u.isdecimal() and not old:
                counts['certain numeral positions']+=1
                counts['covered']+=int(u in key)
            if u.endswith('?') and u[:-1].isdecimal():
                counts['doubtful figures']+=1
            result.append(key[u] if u in key else ('['+u+']' if u.isdecimal() or u.endswith('?') else u))
        print(row['line'], '·'.join(result), sep='\t')
print(dict(counts))

expected = {
    'upper': (107, 121, 3),
    'lower': (195, 202, 1),
    'upper-rechecked': (112, 121, 3),
    'lower-rechecked': (197, 202, 1),
}
observed = counts['covered'], counts['certain numeral positions'], counts['doubtful figures']
assert observed == expected[mode], (mode, observed, expected[mode])
