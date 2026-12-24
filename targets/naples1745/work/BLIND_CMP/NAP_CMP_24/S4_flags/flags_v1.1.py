# NAP-CMP-24 step 4 v1.1 (from NAP-CMP-23 flags_v1.0.py): records under 90.0% agreement, for a person's look; plus the R8105 3-versus-7 sensitivity (method v1.1 s.5). python3 -I flags_v1.1.py
import csv, collections, os, json, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SUF = sys.argv[1] if len(sys.argv) > 1 else 'v1.1'
R = [r for r in csv.reader(open('../S1_align/align_per_record_%s.tsv' % SUF), delimiter='\t') if r and not r[0].startswith('#')]
H = R[0]; R = R[1:]
D = [r for r in csv.reader(open('../S2_disagree/disagreements_%s.tsv' % SUF), delimiter='\t') if r and not r[0].startswith('#')][1:]
C = json.load(open('../S1_align/columns_%s.json' % SUF))
out = open('flags_%s.tsv' % SUF, 'w')
out.write('# records with agreement < 90.0%% (method s.7); near misses (90.0 to 91.0%%) listed as NEAR, not flagged\n')
out.write('record\tstatus\tagreement\tdisagreements\ttop_lines(blind page line: count)\ttop_DIFFER_pairs(ours>blind: count)\tA_SIGN_cols\tagreement_if_sign_equals_2\n')
for r in R:
    if r[0] == 'TOTAL': continue
    a, n = map(int, r[-1].split(' = ')[0].split('/')); pct = 100.0 * a / n
    if pct >= 91.0: continue
    st = 'FLAG' if pct < 90.0 else 'NEAR'
    c = collections.Counter((x[1], x[2]) for x in D if x[0] == r[0])
    top = ', '.join('%s L%s: %d' % (p, l, k) for (p, l), k in c.most_common(5))
    pr = collections.Counter('%s>%s' % (x[7], x[8]) for x in D if x[0] == r[0] and x[9] == 'DIFFER')
    asg = int(r[H.index('A_SIGN')])
    out.write('\t'.join([r[0], st, r[-1], str(sum(c.values())), top, ', '.join('%s: %d' % kv for kv in pr.most_common(4)), str(asg), '%d/%d = %.2f%%' % (a + asg, n, 100.0 * (a + asg) / n)]) + '\n')
if 'R8105' in C:  # R8105 sensitivity: DIFFER columns where blind has 3 (or an option set holding 3) and ours has 7
    rr = next(x for x in R if x[0] == 'R8105'); a, n = map(int, rr[-1].split(' = ')[0].split('/'))
    k37 = sum(1 for c in C['R8105']['cols'] if c['cls'] == 'DIFFER' and c['o'][0] == '7' and (c['b'][0] == '3' or (c['b'][2] and '3' in c['b'][2])))
    k73 = sum(1 for c in C['R8105']['cols'] if c['cls'] == 'DIFFER' and c['o'][0] == '3' and (c['b'][0] == '7' or (c['b'][2] and '7' in c['b'][2])))
    nd = sum(1 for c in C['R8105']['cols'] if c['cls'] == 'DIFFER')
    out.write('# R8105 3 v 7 (reader\'s SYSTEMIC DOUBT): %d of %d DIFFER columns are ours 7 against blind 3; %d are ours 3 against blind 7. If ours-7/blind-3 counted as agreeing: %d/%d = %.2f%%. Not applied.\n' % (k37, nd, k73, a + k37, n, 100.0 * (a + k37) / n))
out.write('# AI-checked; no person has checked this by hand.\n')
out.close(); print(open('flags_%s.tsv' % SUF).read())
