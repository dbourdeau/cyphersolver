"""draft_N.py <calls file>: expand short calls into CHECK_DRAFT.tsv rows (page line tok_index new class note crop).
Calls file lines: 'page L tok code new | note' ; code c=confirmed, cm=confirmed (moderate), x=changed, xm=changed (moderate),
u=undecided; new '=' keeps the label (doubt mark removed); new '-' removes the token. Class prefix 'doubt-' if the target is doubt-marked (doubt or
doubt+slip in targets_N.tsv), else 'slip-'. Crop column: every crop file of that sign in crops/regions.tsv. Rows replace any
earlier row for the same sign (last call wins); every row must be a target."""
import sys, os, re
T = {(r[0], r[1], r[2]): r for r in (l.rstrip('\n').split('\t') for l in open('targets_N.tsv', encoding='utf-8')) if r[0] != 'page'}
C = {}
for l in open('crops/regions.tsv', encoding='utf-8'):
    fn = l.split('\t')[0].split('/')[-1]; m = re.match(r'crop_p(\d+)_(L\d+)_t(\d+)', fn)
    if m: C.setdefault(m.groups(), [])
    if m and fn not in C[m.groups()]: C[m.groups()].append(fn)
cls = {'c': 'confirmed', 'cm': 'confirmed-moderate', 'x': 'changed', 'xm': 'changed-moderate', 'u': 'undecided'}
rows = {}
if os.path.exists('CHECK_DRAFT.tsv'):
    for l in open('CHECK_DRAFT.tsv', encoding='utf-8').read().split('\n')[1:]:
        f = l.split('\t')
        if len(f) == 7: rows[(f[0], f[1], f[2])] = f
for l in open(sys.argv[1], encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    head, note = l.rstrip('\n').split('|', 1)
    f = head.split(); p, L, ti, code = f[:4]; new = " ".join(f[4:])
    k = (p, L, ti); t = T[k]
    if new == '=': new = t[3].rstrip('?')
    if new == '-': new = ''
    pre = 'doubt-' if t[4].startswith('doubt') else 'slip-'
    rows[k] = [p, L, ti, new, pre + cls[code], note.strip(), ';'.join(C.get(k, []))]
ks = sorted(rows, key=lambda k: (int(k[0]), k[1], int(k[2])))
open('CHECK_DRAFT.tsv', 'w', encoding='utf-8').write('page\tline\ttok_index\tnew\tclass\tnote\tcrop\n' + '\n'.join('\t'.join(rows[k]) for k in ks) + '\n')
print(len(rows), 'rows of', len(T), 'targets; missing crops:', [k for k in ks if not rows[k][6]])
