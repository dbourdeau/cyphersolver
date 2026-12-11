"""Write transcription/groups/<document>.txt: the settled cipher groups only, one run per line, for measuring
(python docs/_check_profile.py --measure ... --digits). A doubtful group {a|b} stays one token.
Usage: python scripts/groups.py   (run from targets/flemming1716/)"""
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
DOCS = {'03-0390': ['03-0390'], '03-0313': ['03-0313'], '03-0331': ['03-0331'], '03-0137': ['03-0137', '03-0139'],
        '03-0147': ['03-0147'], '04-0096': ['04-0096'], '04-0248': ['04-0248']}
out = HERE / 'transcription' / 'groups'
out.mkdir(exist_ok=True)
for doc, parts in DOCS.items():
    lines = ['# %s: settled cipher groups of %s, one run per line' % (doc, ', '.join(p + '_settled.tsv' for p in parts))]
    for p in parts:
        with open(HERE / 'transcription' / (p + '_settled.tsv'), encoding='utf-8', newline='') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                lines.append(r['numbers'].replace('{', '').replace('}', '').replace('|', '/'))
    (out / (doc + '.txt')).write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    print((out / (doc + '.txt')).relative_to(HERE).as_posix())
