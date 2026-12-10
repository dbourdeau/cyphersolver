"""key/key_v2.tsv = key/key.tsv (as merged, unchanged) + the values of key/values_after_1758.tsv (added or regraded after
the 1758 held-out test). Usage: python3 -I build_key_after_1758.py key/key.tsv key/values_after_1758.tsv out.tsv"""
import sys
key, new, out = sys.argv[1:4]
head, rows = [], {}
for l in open(key, encoding='utf-8'):
    if l.startswith('#'):
        head.append(l); continue
    if l.strip():
        r = l.rstrip('\n').split('\t'); rows[r[0]] = r
for l in open(new, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    g, v, grade, ctx = l.rstrip('\n').split('\t')
    rows[g] = [g, v, f'{grade}: {ctx}']
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.writelines(head)
    for g in sorted(rows, key=int):
        f.write('\t'.join(rows[g]) + '\n')
