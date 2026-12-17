"""Write validation.tsv (cipher form TAB value) from prinz-ai's position table, for docs/_validate.py."""
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = csv.DictReader(open(HERE / 'prinz_2026-12-17' / 'positions.tsv', encoding='utf-8', newline=''), delimiter='\t')
out = ['# model: it-cinquecento', '# source: prinz_2026-12-17/positions.tsv (form, value; issue #2600)',
       '# note: silent signs, stops, continuations and traces are nulls (-); unvalued positions ?']
for r in rows:
    v = r['value']
    if r['form'] in ('part', 'trace'): continue
    out.append(f"{r['form']}\t{'-' if v == '_' else ('?' if '?' in v else v.lower())}")
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(out) - 3, 'tokens')
