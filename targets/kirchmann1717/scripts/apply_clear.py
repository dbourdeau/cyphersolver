"""apply_clear.py: apply the settler's calls to the collated clear text of N1 (RULE_N1_CLEAR.md, point 5). Claude Opus 5.5, 21 Dec 2026.
python3 -I scripts/apply_clear.py   (from the target folder): reads transcriptions/n1_clear/collate/MERGED_<page>.tsv and
transcriptions/n1_clear/CALLS_S.tsv, writes transcriptions/n1_clear/settled/<page>.tsv (page, line, text). A call that is
sure or likely gives its reading; any other leaves {A|B} (ambiguous) or [...] (ink absent)."""
import csv
from pathlib import Path
H = Path(__file__).resolve().parent.parent; D = H / 'transcriptions' / 'n1_clear'
P = {r['id']: r for r in csv.DictReader(open(D / 'collate' / 'PLACES.tsv', encoding='utf-8'), delimiter='\t')}
C = {r['id']: r for r in csv.DictReader(open(D / 'CALLS_S.tsv', encoding='utf-8'), delimiter='\t')}
(D / 'settled').mkdir(exist_ok=True)
for f in sorted((D / 'collate').glob('MERGED_*.tsv')):
    page = f.stem[7:]; lines = {}
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
        t = r['token']
        if t.startswith('@D'):
            pid = t.strip('@'); c = C[pid]
            if c['confidence'] in ('sure', 'likely') and c['reading'] != 'cannot tell': t = c['reading']
            elif 'ABSENT' in c['ink']: t = '[...]'
            else: t = '{%s|%s}' % (P[pid]['A'], P[pid]['B'])
        if t: lines.setdefault(r['line'], []).append(t)
    with open(D / 'settled' / f'{page}.tsv', 'w', encoding='utf-8') as o:
        o.write('page\tline\ttext\n')
        for ln in sorted(lines, key=int): o.write(f'{page}\t{ln}\t{" ".join(lines[ln])}\n')
    print(page, 'settled')
