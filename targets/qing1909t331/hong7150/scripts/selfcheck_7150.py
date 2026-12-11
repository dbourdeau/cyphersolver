"""Apply frozen H1 to the groups of the 7150 alignment (data/H_align_7150.tsv) and list every decoded group whose
character differs from the aligned printed character. Run from this folder: python3 scripts/selfcheck_7150.py
(writes data/selfcheck_7150.txt)."""
import csv
K = {}
for l in open('frozen/H1_hong_key.tsv', encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f = l.rstrip('\n').split('\t'); K[f[1]] = f[0]
N = {'強': '强', '為': '爲', '眾': '衆'}
n = ok = 0; bad = []
for r in csv.DictReader(open('data/H_align_7150.tsv', encoding='utf8'), delimiter='\t'):
    ch, code = r['char'], r['reading']
    if ch in ('-', '') or not code or code not in K: continue
    n += 1; d = K[code]
    if N.get(d, d) == N.get(ch, ch): ok += 1
    else: bad.append(f"part {r['part']} p. {r['page']} row {r['row']} col {r['col']}: {code} = {d} in H1, print has {ch}")
out = [f'H1-decoded groups of 7150 on its own alignment: {n}; same character as the print: {ok}; different: {len(bad)}'] + bad
open('data/selfcheck_7150.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n'); print('\n'.join(out))
