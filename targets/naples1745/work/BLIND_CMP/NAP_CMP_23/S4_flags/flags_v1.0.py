# NAP-CMP-23 step 4 v1.0: records under 90.0% agreement, for a person's look. python3 -I flags_v1.0.py
import csv, collections, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = [r for r in csv.reader(open('../S1_align/align_per_record_v1.0.tsv'), delimiter='\t') if r and not r[0].startswith('#')]
H = R[0]; R = R[1:]
D = [r for r in csv.reader(open('../S2_disagree/disagreements_v1.0.tsv'), delimiter='\t') if r and not r[0].startswith('#')][1:]
out = open('flags_v1.0.tsv', 'w')
out.write('# records with agreement < 90.0%% (method s.7); near misses (90.0 to 91.0%%) listed as NEAR, not flagged\n')
out.write('record\tstatus\tagreement\tdisagreements\ttop_lines(blind page line: count)\tA_SIGN_cols\tagreement_if_a_equals_2\n')
for r in R:
    if r[0] == 'TOTAL': continue
    a, n = map(int, r[-1].split(' = ')[0].split('/')); pct = 100.0 * a / n
    if pct >= 91.0: continue
    st = 'FLAG' if pct < 90.0 else 'NEAR'
    c = collections.Counter((x[1], x[2]) for x in D if x[0] == r[0])
    top = ', '.join('%s L%s: %d' % (p, l, k) for (p, l), k in c.most_common(5))
    asg = int(r[H.index('A_SIGN')])
    out.write('\t'.join([r[0], st, r[-1], str(sum(c.values())), top, str(asg), '%d/%d = %.2f%%' % (a + asg, n, 100.0 * (a + asg) / n)]) + '\n')
out.close(); print(open('flags_v1.0.tsv').read())
