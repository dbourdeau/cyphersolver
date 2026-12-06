"""List, for every cipher line of the held-out letter, the gloss words of A and of B joined in group order ('>' and
empty glosses dropped), lines matched as in compare_blind (same image, nearest y within 40 px).
usage: gloss_lines.py A.tsv B.tsv letter out.tsv"""
import csv, sys, collections
def load(p, L):
    D = collections.OrderedDict()
    for r in csv.DictReader(open(p, encoding='utf8'), delimiter='\t'):
        if r['letter'] != L: continue
        D.setdefault((r['image'], r['line'], int(float(r['y'] or 0))), []).append(r)
    return D
A, B = load(sys.argv[1], sys.argv[3]), load(sys.argv[2], sys.argv[3])
def gl(rs): return ' '.join(g for g in ((r['gloss'] or '').strip() for r in rs) if g and g != '>')
w = csv.writer(open(sys.argv[4], 'w', encoding='utf8'), delimiter='\t'); w.writerow(['n', 'image', 'lineA', 'yA', 'lineB', 'glossA', 'glossB'])
used = set(); n = 0
for ka, ra in A.items():
    c = [kb for kb in B if kb[0] == ka[0] and abs(kb[2] - ka[2]) <= 40 and kb not in used]
    kb = min(c, key=lambda k: abs(k[2] - ka[2])) if c else None
    if kb: used.add(kb)
    n += 1; w.writerow([n, ka[0], ka[1], ka[2], kb[1] if kb else '', gl(ra), gl(B[kb]) if kb else ''])
for kb, rb in B.items():
    if kb not in used: n += 1; w.writerow([n, kb[0], '', kb[2], kb[1], '', gl(rb)])
print(n)
