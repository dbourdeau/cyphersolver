"""monterrey1675, 26 Dec 2026: key v6 = key v5 with the changes of verification/key_v6_evidence.tsv (columns code, key v5, key v6).
Usage (from the target folder): python3 -I scripts/build_key_v6.py [OUTPUT FILE]   without a file it compares with verification/key_v6.tsv"""
import sys
def rows(p): return [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip()]
key = {}
for r in rows('verification/key_v5.tsv'):
    if r[0] != 'code' and not r[0].startswith('#'): key[r[0]] = r[1] if len(r) > 1 else ''
for r in rows('verification/key_v6_evidence.tsv')[1:]:
    old = key.get(r[0], '(not in key)')
    if old != r[1]: sys.exit(f'{r[0]}: key v5 has {old}, the table says {r[1]}')
    if r[2] == '(removed)': del key[r[0]]
    else: key[r[0]] = r[2]
text = ''.join(f'{c}\t{v}\n' for c, v in key.items())
if len(sys.argv) > 1: open(sys.argv[1], 'w', encoding='utf-8').write(text)
else:
    same = sorted(text.splitlines()) == sorted(open('verification/key_v6.tsv', encoding='utf-8').read().splitlines())
    print('key v5 + table = key v6:', same, len(key), 'codes'); sys.exit(not same)
