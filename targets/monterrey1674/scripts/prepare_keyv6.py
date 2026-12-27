"""monterrey1674, 26 Dec 2026: makes the group files that key v6 is counted on, <letter>_prepared.tsv, from merged.tsv.
What it does, in this order:
1. applies corrections.tsv (each place with its reason: some were looked at again on the image; at the rows marked "rule"
   merge_reread.py had picked a sign against the rule, and the rule is followed here);
2. brings the two readers' different names for one shape to one name (NAMES below). Which name means which shape was fixed
   on translated control pages: a g named gT or gB by F1 and ~q (short straight barred tail) by F2 is the sign ta;
3. replaces the repeat sign ~8, and the sign ~7 used in the same way, by the group before it (repeat_signs.tsv);
4. marks a code word before a vowel digit (2 a, 3 e, 4 i, 5 o) with ', since it is then only a stem;
5. writes a figure followed by the caret as a plain number (#n4, #n5, #n27).
The letter 335R (May) is not in merged.tsv: its groups come from 0505_335R_one_reader.tsv, with one correction.
Usage (from the target folder): python3 -I scripts/prepare_keyv6.py [OUTPUT FOLDER/]"""
import sys
R = 'transcription/reread_2026-12-26/'; OUT = sys.argv[1] if len(sys.argv) > 1 else R
DOC = {'340R': '04xx', '341L': '04xx', '160R': '0509', '161L': '0509', '161R': '0509', '192R': '0629', '251R': '09xx_f247', '252L': '09xx_f247', '343R': 'undated_343R'}
VOWEL = {'2', '3', '4', '5'}
STEM = {l.split('\t')[0][:-1] for l in open('verification/key_v6.tsv', encoding='utf-8') if l.split('\t')[0].endswith("'")}
NAMES = {'gT|~q|~g': 'gB', 'gB|~q|~g': 'gB', 'gT|~q|9': 'gB', 'gT|~q|g': 'gB', 'fL2|~#L|#tl': '#tl', 'gP|q': 'gP', '#lam|#|#lambda': '#lam',
         '#eur|~e|~c': '~e', '#ff|#ffb|#sbar': '#ff', 'g': 'gP', '~g': 'gB', 'f': 'fL2', 't^': 't1.', '#init|#C|#E': ''}
fix = {}
for l in open(R + 'corrections.tsv', encoding='utf-8'):
    if l.startswith(('#', 'page\t')): continue
    p, n, a, b = l.split('\t')[:4]; fix.setdefault((p, n), []).append((a, b))
out, rep = {}, []
for l in open(R + 'merged.tsv', encoding='utf-8'):
    p, n, g = l.rstrip('\n').split('\t'); g = f' {g} '
    for a, b in fix.pop((p, n), []):
        if g.count(f' {a} ') != 1: sys.exit(f'{p} {n}: "{a}" not found once')
        g = g.replace(f' {a} ', f' {b} ')
    t = [x for x in (NAMES.get(x, x) for x in g.split()) if x]
    for i, x in enumerate(t):
        if x in ('~8', '~7') and i: t[i] = t[i - 1]; rep.append((p, n, str(i + 1), x, t[i]))
    for i in range(len(t) - 1):
        if t[i] in STEM and t[i + 1] in VOWEL: t[i] += "'"
        if t[i + 1].startswith('#lam'): t[i] = '#n' + t[i]; t[i + 1] = ''
    out.setdefault(DOC[p], []).append('\t'.join([p[:-1], p[-1], n, ' '.join(x for x in t if x)]))
may = open(R + '0505_335R_one_reader.tsv', encoding='utf-8').read().splitlines()
for i, l in enumerate(may):
    f = l.split('\t')
    for a, b in fix.pop((f[0] + f[1], f[2]), []):
        g = f' {f[3]} '
        if g.count(f' {a} ') != 1: sys.exit(f'335R {f[2]}: "{a}" not found once')
        may[i] = '\t'.join(f[:3] + [g.replace(f' {a} ', f' {b} ').strip()])
if fix: sys.exit(f'corrections not used: {fix}')
for d, L in out.items(): open(OUT + d + '_prepared.tsv', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
open(OUT + '0505_prepared.tsv', 'w', encoding='utf-8').write('\n'.join(may) + '\n')
open(OUT + 'repeat_signs.tsv', 'w', encoding='utf-8').write('page\tline\tplace in the line\tsign\tgroup repeated\n' + ''.join('\t'.join(r) + '\n' for r in rep))
