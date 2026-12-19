# Map a helper's READING.tsv (R01...) back to exam ids. kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
import sys, csv, json
key = json.load(open(sys.argv[1])); fold = sys.argv[2]; out = open(sys.argv[4], 'a', encoding='utf-8')
for row in csv.reader(open(sys.argv[3], encoding='utf-8'), delimiter='\t'):
    if not row or not row[0].strip().startswith('R'): continue
    fn = row[0].strip(); fn = fn if fn.endswith('.png') else fn + '.png'
    out.write(key[f'{fold}/read/{fn}'] + '\t' + row[1].replace('?', ' ') + '\n')
