"""Compare two blind transcriptions (TSV: letter image line y grp signs gloss).
Lines are matched by (letter, image) and nearest y (within 40 px); groups by difflib on sign strings;
inside matched groups, tokens by difflib. Writes agreement stats and a disagreement list for the adjudicator.
usage: compare_blind.py A.tsv B.tsv out_dir [letters,comma,separated]"""
import csv, sys, difflib, os, collections
def load(p):
    rows = list(csv.DictReader(open(p, encoding='utf8'), delimiter='\t'))
    L = collections.OrderedDict()
    for r in rows:
        k = (r['letter'], r['image'], int(float(r['y'] or 0)), r['line'])
        L.setdefault(k, []).append(r)
    return L
A, B = load(sys.argv[1]), load(sys.argv[2]); out = sys.argv[3]
only = set(sys.argv[4].split(',')) if len(sys.argv) > 4 else None
os.makedirs(out, exist_ok=True)
dis = []; stats = collections.Counter()
bkeys = list(B.keys()); used = set()
for ka, ra in A.items():
    if only and ka[0] not in only: continue
    cands = [kb for kb in bkeys if kb[0] == ka[0] and kb[1] == ka[1] and abs(kb[2] - ka[2]) <= 40 and kb not in used]
    if not cands:
        stats['lines_only_A'] += 1; dis.append([ka[0], ka[1], ka[3], ka[2], '', 'LINE_ONLY_A', ' | '.join(r['signs'] for r in ra), '']); continue
    kb = min(cands, key=lambda k: abs(k[2] - ka[2])); used.add(kb); rb = B[kb]
    ga = [r['signs'].strip() for r in ra]; gb = [r['signs'].strip() for r in rb]
    sm = difflib.SequenceMatcher(None, ga, gb, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            stats['groups_equal'] += i2 - i1; stats['tokens_equal'] += sum(len(g.split()) for g in ga[i1:i2]); continue
        if op == 'replace' and i2 - i1 == j2 - j1:
            for i, j in zip(range(i1, i2), range(j1, j2)):
                ta, tb = ga[i].split(), gb[j].split()
                tm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
                stats['tokens_equal'] += sum(b.size for b in tm.get_matching_blocks())
                stats['groups_differ'] += 1
                dis.append([ka[0], ka[1], ka[3], ka[2], ra[i]['grp'] + '/' + rb[j]['grp'], 'GROUP', ga[i], gb[j]])
        else:
            stats['blocks_struct'] += 1
            dis.append([ka[0], ka[1], ka[3], ka[2], ','.join(r['grp'] for r in ra[i1:i2]) + '/' + ','.join(r['grp'] for r in rb[j1:j2]),
                        'SPLIT', ' | '.join(ga[i1:i2]), ' | '.join(gb[j1:j2])])
for kb in bkeys:
    if kb in used or (only and kb[0] not in only): continue
    stats['lines_only_B'] += 1; dis.append([kb[0], kb[1], kb[3], kb[2], '', 'LINE_ONLY_B', '', ' | '.join(r['signs'] for r in B[kb])])
w = csv.writer(open(os.path.join(out, 'DISAGREEMENTS.tsv'), 'w', encoding='utf8'), delimiter='\t')
w.writerow(['n', 'letter', 'image', 'lineA', 'yA', 'grpA/grpB', 'kind', 'A', 'B'])
for n, d in enumerate(dis, 1): w.writerow([n] + d)
print(dict(stats), 'disagreements', len(dis))
