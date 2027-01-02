"""Write transcription/groups/<document>.txt: the settled cipher groups only, one run per line, for measuring
(python docs/_check_profile.py --measure ... --digits). A doubtful group {a|b} stays one token.
Usage: python scripts/groups.py   (run from targets/flemming1716/)"""
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
DOCS = {'03-0390': ['03-0390'], '03-0313': ['03-0313'], '03-0331': ['03-0331'], '03-0137': ['03-0137', '03-0139'],
        '03-0147': ['03-0147'], '04-0096': ['04-0096'], '04-0248': ['04-0248']}
# the papers counted for the first time on 1 Jan 2027, each under its own name
for p in sorted((HERE / 'reading').glob('*.md')) + sorted((HERE / 'manteuffel-aug1716b' / 'reading').glob('*.md')):
    if p.stem != '03-0139':
        DOCS.setdefault(p.stem, [p.stem])
out = HERE / 'transcription' / 'groups'
out.mkdir(exist_ok=True)
for doc, parts in DOCS.items():
    lines = ['# %s: settled cipher groups of %s, one run per line' % (doc, ', '.join(p + '_settled.tsv' for p in parts))]
    for p in parts:
        src = HERE / 'transcription' / (p + '_settled.tsv')
        src = src if src.exists() else next(HERE.glob('*/transcription/%s_settled.tsv' % p))  # the August papers keep their own folders
        with open(src, encoding='utf-8', newline='') as f:
            for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                lines.append(r['numbers'].replace('{', '').replace('}', '').replace('|', '/'))
    (out / (doc + '.txt')).write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    print((out / (doc + '.txt')).relative_to(HERE).as_posix())
