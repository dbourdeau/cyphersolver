"""Compare reader Z (pivot) and lead reader L page by page: the cipher tokens of each image+side are flattened in line
order and aligned with difflib; each differing place is reported with Z's line and position. Doubt marks, commas, full
stops and colons ignored; j -> f. Usage: python3 compare_page.py Z.tsv L.tsv OUT.tsv"""
import re, sys, difflib
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        for i, t in enumerate(x for x in re.findall(r'\{[^}]*\}|\S+', f[3]) if not x.startswith('{') and x not in (',', '.', ':', '.?', ',?')):
            d.setdefault(f[0] + f[1], []).append((int(f[2]), i + 1, 'f' if t == 'j' else t))
    return d
Z, L = load(sys.argv[1]), load(sys.argv[2])
norm = lambda t: t.replace('?', '')
out = []; same = tot = 0
for pg in sorted(set(Z) | set(L)):
    a, b = Z.get(pg, []), L.get(pg, [])
    sm = difflib.SequenceMatcher(None, [norm(x[2]) for x in a], [norm(x[2]) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; tot += i2 - i1; continue
        tot += max(i2 - i1, j2 - j1)
        ln, pos = (a[i1][0], a[i1][1]) if i1 < len(a) else (a[-1][0], a[-1][1] + 1)
        out.append(f'{pg}\t{ln}\t{pos}\t{" ".join(x[2] for x in a[i1:i2]) or "-"}\t{" ".join(x[2] for x in b[j1:j2]) or "-"}\t{b[j1][0] if j1 < len(b) else "-"}')
open(sys.argv[3], 'w').write('page\tline(Z)\tpos(Z)\tZ\tL\tline(L)\n' + '\n'.join(out) + '\n')
print(f'{same} of {tot} positions identical; {len(out)} differing places')
