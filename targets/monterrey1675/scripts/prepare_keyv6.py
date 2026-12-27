"""monterrey1675, 26 Dec 2026: makes the group files that key v6 is counted on, <letter>_prepared.tsv, from merged.tsv.
What it does, in this order:
1. applies corrections.tsv (each place with its reason: two were looked at again on the image; at five both readers wrote both
   signs. 152L l.11 is left open; at the four rows marked "rule" merge_reread.py had picked a sign against the rule. All five words are holes;
   scripts/cut_groups.py has them in the second figure);
2. leaves out struck groups (~x), unless a reader left the place open (a|b);
3. replaces the repeat sign N by the group before it (the places are listed in repeat_signs.tsv). It is left as N after a
   sign that is not a group and at 260L l.16, where the end of the line is lost;
4. marks a code word that stands before a vowel sign (+, #dcross, #wave, T) with ', since it is then only a stem.
Usage (from the target folder): python3 -I scripts/prepare_keyv6.py [OUTPUT FOLDER/]"""
import sys
R = 'transcription/reread_2026-12-26/'; OUT = sys.argv[1] if len(sys.argv) > 1 else R
DOC = {'151R': '0814', '152L': '0814', '152R': '0814', '235R': '0703', '236L': '0703', '259R': '0717', '260L': '0717'}
VOWEL = {'+', '#dcross', '#wave', 'T'}
STEM = {l.split('\t')[0][:-1] for l in open('verification/key_v6.tsv', encoding='utf-8') if l.split('\t')[0].endswith("'")}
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
    t = [x for x in g.split() if not (x.startswith('~') and '|' not in x)]
    for i, x in enumerate(t):
        if x == 'N' and i and not t[i - 1].startswith('#') and (p, n) != ('260L', '16'): t[i] = t[i - 1]; rep.append((p, n, str(i + 1), t[i]))
    for i in range(len(t) - 1):
        if t[i] in STEM and t[i + 1] in VOWEL: t[i] += "'"
    out.setdefault(DOC[p], []).append('\t'.join([p[:-1], p[-1], n, ' '.join(t)]))
if fix: sys.exit(f'corrections not used: {fix}')
for d, L in out.items(): open(OUT + d + '_prepared.tsv', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
open(OUT + 'repeat_signs.tsv', 'w', encoding='utf-8').write('page\tline\tplace in the prepared line\tgroup repeated\n' + ''.join('\t'.join(r) + '\n' for r in rep))
