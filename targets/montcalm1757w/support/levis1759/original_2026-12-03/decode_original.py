"""Decode the settled original figures of the passage with code W v2 (the tables hashed in freeze/MANIFEST.sha256).
Usage: python3 -I decode_original.py KEY_DIR FIGURES OUT.tsv
KEY_DIR holds W_1757_attestations.tsv and W_v2_levis1759.tsv (from support/levis1759/: ../../key)
Passage = line 1 group 6 to line 18 group 4 (the groups the interlinear French does not render)."""
import sys, re, unicodedata
fd, figp, outp = sys.argv[1:4]
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s)
key = {}
for i, line in enumerate(open(f'{fd}/W_1757_attestations.tsv', encoding='utf-8')):
    p = line.rstrip('\n').split('\t')
    if i == 0 or len(p) < 2 or not p[0].strip().isdigit(): continue
    best, bc = None, -1
    for part in p[1].split(';'):
        m = re.match(r'\s*(.*?)\s*\((\d+)\)\s*$', part)
        if m and int(m.group(2)) > bc and norm(m.group(1)): best, bc = norm(m.group(1)), int(m.group(2))
    if best: key[p[0].strip()] = (best, '1757')
for line in list(open(f'{fd}/W_v2_levis1759.tsv', encoding='utf-8'))[1:]:
    p = line.rstrip('\n').split('\t')
    if p[0] not in key and len(p) > 1 and p[1]: key[p[0]] = (p[1], 'v2')
rows = []
for line in open(figp, encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    n, g = line.rstrip('\n').split('\t'); n = int(n)
    for i, x in enumerate(g.split()):
        if (1, 6) <= (n, i + 1) <= (18, 4): rows.append((n, i + 1, x))
with open(outp, 'w', encoding='utf-8', newline='') as f:
    f.write('line\tpos\tgroup\tvalue\tsource\n')
    for n, i, x in rows:
        v, s = key.get(x, ('', 'unread' if '?' in x else 'no value'))
        f.write(f'{n}\t{i}\t{x}\t{v}\t{s}\n')
tot = len(rows); val = sum(1 for _, _, x in rows if x in key)
print(f'groups {tot}; with a value {val} (1757: {sum(1 for _,_,x in rows if x in key and key[x][1]=="1757")}); unsettled digits {sum(1 for _,_,x in rows if "?" in x)}')
cur = None
for n, i, x in rows:
    if n != cur: print(); print(f'{n:2d}', end=' '); cur = n
    v = key.get(x)
    print((v[0] + ('' if v[1] == '1757' else '°')) if v else f'[{x}]', end=' ')
print()
