"""K_hand_A.tsv + window hits on F5A 45 (A, B1, B2) -> K_inde1766_hand.tsv. Status, set after the test was run: confirmed = value of 2+ letters
found at half or more of its occurrences in F5A 45, two hits or more; one hit = found at its only tested occurrence(s) once; contradicted = 3+ occurrences
and under a third found; untested = absent from F5A 45, or a one-letter value; published = value known before. Run from this folder:
python3 -I build_table.py"""
import re, sys, unicodedata, collections
D = '../verification/consolidation/inputs/'
def n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]', '', w).replace('j', 'i').replace('v', 'u').replace('y', 'i')
occ = collections.defaultdict(list)
for f in ('F5A_A_train.txt', 'F5A_B1_train.txt', 'F5A_B2.txt'):
    rows = [l.rstrip('\n').split('|') for l in open(D + f, encoding='utf-8') if '|' in l and l[0] != '#']
    G = [n(r[0]) for r in rows]
    for i, r in enumerate(rows):
        w = (G[i-1][-14:] if i else '') + G[i] + (G[i+1][:14] if i + 1 < len(G) else '')
        for c in re.findall(r'(?<!\d)\d+(?!\d|\?)', r[1]): occ[c].append(w)
cnt = collections.Counter(); out = ['code\tvalue\tplaces_C2_99_A\thits_F5A_45\tstatus']
for l in list(open('K_hand_A.tsv'))[1:]:
    c, v, lev, pl, seen = l.rstrip('\n').split('\t'); o = occ[c]; h = sum(n(v) in w for w in o)
    if seen == 'yes': s = 'published'
    elif not o or len(v) < 2: s = 'untested'
    elif h >= 2 and h * 2 >= len(o): s = 'confirmed'
    elif len(o) >= 3 and h * 3 < len(o): s = 'contradicted'
    elif h: s = 'one hit' if h == 1 else 'weak'
    else: s = 'not found'
    cnt[s] += 1; out.append('%s\t%s\t%s\t%d/%d\t%s' % (c, v, pl, h, len(o), s))
open('K_inde1766_hand.tsv', 'w').write('\n'.join(out) + '\n'); print(dict(cnt))
