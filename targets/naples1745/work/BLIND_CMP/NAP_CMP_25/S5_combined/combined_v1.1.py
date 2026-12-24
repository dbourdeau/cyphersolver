# NAP-CMP-24 step 5 v1.1 (NAP-CMP-25; from NAP-CMP-24 combined_v1.0.py, adds N5): combined table N1 + N2 + N3 + N4 + N5, every record, then the total; coverage of R8090-R8145. Reads stamped outputs only. python3 -I combined_v1.0.py
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A23 = str(_HERE.parents[1] / 'NAP_CMP_23'); A24 = str(_HERE.parents[1] / 'NAP_CMP_24'); A25 = str(_HERE.parents[1] / 'NAP_CMP_25')
SRC = [('N2+N3', A23 + '/S1_align/align_per_record_v1.0.tsv', A23 + '/S3_decode/read_figures_v1.0.tsv', A23 + '/S3_controls/controls_v1.0.json'),
       ('N1', A24 + '/S1_align/align_per_record_v1.1.tsv', A24 + '/S3_decode/read_figures_v1.1.tsv', A24 + '/S3_controls/controls_v1.1.json'),
       ('N4', A24 + '/S1_align/align_per_record_N4_v1.0.tsv', A24 + '/S3_decode/read_figures_N4_v1.0.tsv', A24 + '/S3_controls/controls_N4_v1.0.json'),
       ('N5', A25 + '/S1_align/align_per_record_N5_v1.0.tsv', A25 + '/S3_decode/read_figures_N5_v1.0.tsv', A25 + '/S3_controls/controls_N5_v1.0.json')]
def tsv(p): return [r for r in csv.reader(open(p), delimiter='\t') if r and not r[0].startswith('#')]
rows = []
for name, al, rf, ct in SRC:
    A = tsv(al); H = A[0]; F = {r[0]: r for r in tsv(rf)[1:]}; C = json.load(open(ct))
    for r in A[1:]:
        if r[0] == 'TOTAL': continue
        g = dict(zip(H, r)); f = F[r[0]]; c = C[r[0]]
        blind = name if name != 'N2+N3' else ('N2' if r[0] <= 'R8125' else 'N3')
        rows.append([r[0], blind, g['role'], int(g['columns_compared']), int(g['AGREE']) + int(g['AGREE_AB']), int(g['AGREE_AB']), int(g['DIFFER']), int(g['ONLY_OURS']), int(g['ONLY_BLIND']), int(g['UNREAD']), int(g['A_SIGN']),
                     f[3], f[5], f[8], '%d, %d' % (c['key_shuffle_seed_20261112']['rank_of_true'], c['key_shuffle_seed_7']['rank_of_true'])])
rows.sort()
H = ['record', 'blind', 'role', 'compared', 'agree', 'of_which_[a|b]', 'differ', 'only_ours', 'only_blind', 'unread', 'sign(a/r vs 2)', 'first_pass_S', 'in_key_ours', 'in_key_blind', 'ranks(20261112, 7)']
with open('combined_v1.1.tsv', 'w') as f:
    f.write('# NAP-CMP-25 step 5 v1.1: every record, then the total. agreement = agree / compared. The total is not a headline.\n')
    f.write('\t'.join(H + ['agreement']) + '\n')
    T = [0] * 8
    for r in rows:
        assert r[3] == r[4] + r[6] + r[7] + r[8] + r[9] + r[10]
        for i in range(8): T[i] += r[3 + i]
        f.write('\t'.join(map(str, r + ['%d/%d = %.2f%%' % (r[4], r[3], 100.0 * r[4] / r[3])])) + '\n')
    f.write('\t'.join(map(str, ['TOTAL', '', ''] + T + ['', '', '', '', '%d/%d = %.2f%%' % (T[1], T[0], 100.0 * T[1] / T[0])])) + '\n')
    allr = ['R%d' % n for n in range(8090, 8146)]; have = {r[0] for r in rows}
    f.write('# coverage: %d of %d records R8090-R8145 compared here; without a blind reading in this comparison: %s\n' % (len(have), len(allr), ', '.join(x for x in allr if x not in have) or 'none'))
    f.write('# arithmetic check asserted per record: compared = agree + differ + only_ours + only_blind + unread + sign. AI-checked; no person has checked this by hand.\n')
print(open('combined_v1.1.tsv').read())
