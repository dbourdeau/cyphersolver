"""Every settled 48, 93, 94 and 95 in the papers counted for the first time on 1 and 2 Jan 2027, with nine groups before and eight after decoded
with key v3 (48 and 93-95 shown as _). Writes verification/coverage_2027-01/places_48_93_95.tsv; the last column (the letter the word
wants) is kept from the file when it is there. Run from targets/flemming1716/."""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / 'scripts'))
import decode as D
OLD = {'03-0137', '03-0139', '03-0147', '03-0313', '03-0331', '03-0390', '04-0096', '04-0248', '04-0109', '04-0117', '03-0321', '03-0356', '03-0363', '03-0368'}
OUT = HERE / 'verification' / 'coverage_2027-01' / 'places_48_93_95.tsv'
key = D.load_key(HERE / 'key' / 'key_v3.tsv')


def val(kind, x):
    if kind != 'N':
        return '?'
    if x in key:
        a, b = key[x]
        return '<%s>' % b if a == 'code' else b
    return '[%d]' % x


want = {}
if OUT.exists():
    for r in csv.DictReader(open(OUT, encoding='utf-8'), delimiter='\t'):
        want[(r['number'], r['doc'], r['run'], r['group'])] = r['letter_wanted']
rows = []
for p in sorted((HERE / 'reading').glob('*.md')):
    if p.stem in OLD:
        continue
    src = HERE / 'transcription' / (p.stem + '_settled.tsv')
    src = src if src.exists() else next(HERE.glob('*/transcription/%s_settled.tsv' % p.stem))
    for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        t = list(D.tokens(r['numbers']))
        for i, (k, x) in enumerate(t):
            if k == 'N' and x in (48, 93, 94, 95):
                ctx = ''.join(val(*q) for q in t[max(0, i - 9):i]) + '_' + ''.join(val(*q) for q in t[i + 1:i + 9])
                rows.append((x, p.stem, r['run_no'], i + 1, ctx, want.get((str(x), p.stem, r['run_no'], str(i + 1)), '')))
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['number', 'doc', 'run', 'group', 'context', 'letter_wanted'])
    w.writerows(sorted(rows))
print(len(rows), 'places')
