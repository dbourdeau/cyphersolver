"""key/key_v3.tsv = key/key_v2.tsv (unchanged) with the rows of key/values_after_1762.tsv replacing or adding values
(from Choiseul's 1762 cipher and its period decipherment, evidence/choiseul1762/). Usage, from targets/sartine1775:
python3 -I scripts/build_key_v3.py key/key_v2.tsv key/values_after_1762.tsv out.tsv"""
import sys
key, new, out = sys.argv[1:4]
head, rows = [], {}
for l in open(key, encoding='utf-8'):
    if l.startswith('#'):
        head.append(l); continue
    if l.strip():
        r = l.rstrip('\n').split('\t'); rows[r[0]] = r
changed = added = 0
for l in open(new, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    g, v, grade, ev = l.rstrip('\n').split('\t')
    if g in rows: changed += rows[g][1] != v
    else: added += 1
    rows[g] = [g, v, f'{grade}: {ev}']
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.writelines(head)
    for g in sorted(rows, key=int):
        f.write('\t'.join(rows[g]) + '\n')
print(f'key_v3: {len(rows)} groups; {added} added, {changed} values changed, from {new}', file=sys.stderr)
