# NAP-CMP-25 step 1 N5 v1.0 (align_v1.1.py run with nap5.py; NAP-CMP-25 method v1.0): align blind N5 against our frozen first transcriptions.
# python3 -I align_N5_v1.0.py  -> parse_check_N5_v1.0.txt, align_per_record_N5_v1.0.tsv, align_per_line_N5_v1.0.tsv, columns_N5_v1.0.json
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nap5 as nap
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = nap.load_blind()
CL = ['AGREE', 'AGREE_AB', 'DIFFER', 'ONLY_OURS', 'ONLY_BLIND', 'UNREAD', 'A_SIGN']
chk = open('parse_check_N5_v1.0.txt', 'w')
chk.write('# parser check: figures per blind line vs the reader\'s own count; our figures per record\n')
for r in nap.ORDER:
    for p, ls in B[r]:
        for ln, ev, n in ls:
            k = sum(1 for e in ev if e[0] == 'd')
            if k != n: chk.write('MISMATCH %s %s line %s: parsed %d, reader count %d (symbols: %s)\n' % (r, p, ln, k, n, ' '.join(e[1] + ('?' if e[2] else '') for e in ev if e[0] == 'd' and e[1] == 'a')))
rows = []; cols_out = {}; lines = collections.OrderedDict()
for r in nap.ORDER:
    op = nap.parse_ours(r); bp = B[r]
    units, mode, left = nap.units_for(r, op, bp)
    for x in left: chk.write('LEFT OUT (one side only, method v1.1 s.4): %s\n' % x)
    cnt = collections.Counter(); allcols = []
    nO = nB = 0; ab_detail = collections.Counter()
    for lab, A, Bf in units:
        al, dist = nap.align(A, Bf)
        cols = []
        for i, j in al:
            o = A[i] if i is not None else None; b = Bf[j] if j is not None else None
            cols.append(dict(o=i, b=j, cls=nap.classify(o, b)))
        dr = nap.doubled_runs(cols, A, Bf)
        lastb = None
        for k, c in enumerate(cols):
            o = A[c['o']] if c['o'] is not None else None; b = Bf[c['b']] if c['b'] is not None else None
            if b is not None: lastb = b
            ref = b or lastb or (Bf[0] if Bf else None)
            key = (r, ref['page'] if ref else '-', ref['line'] if ref else 0)
            L = lines.setdefault(key, collections.Counter()); L[c['cls']] += 1; L['cols'] += 1
            if b is not None: L['blind_figs'] += 1
            cnt[c['cls']] += 1
            allcols.append(dict(unit=lab, cls=c['cls'], doubled=dr.get(k, ''),
                                o=None if o is None else [o['sym'], o['doubt'], o['page'], o['line'], o['pos'], c['o']],
                                b=None if b is None else [b['sym'], b['doubt'], sorted(b['opts']) if b['opts'] else None, b['page'], b['line'], b['pos'], c['b']]))
        nO += len(A); nB += len(Bf)
    tot = sum(cnt[c] for c in CL); ag = cnt['AGREE'] + cnt['AGREE_AB']
    assert tot == len(allcols)
    assert sum(1 for c in allcols if c['o'] is not None) == nO and sum(1 for c in allcols if c['b'] is not None) == nB  # every figure in exactly one column
    rows.append([r, nap.REC[r][5], mode, nO, nB, tot] + [cnt[c] for c in CL] + [sum(1 for c in allcols if c['doubled']), '%d/%d = %.2f%%' % (ag, tot, 100.0 * ag / tot)])
    cols_out[r] = dict(mode=mode, cols=allcols)
    chk.write('%s: ours %d figures, blind %d figures, alignment %s\n' % (r, nO, nB, mode))
chk.close()
H = ['record', 'role', 'alignment_unit', 'ours_figures', 'blind_figures', 'columns_compared'] + CL + ['cols_in_doubled_runs', 'agreement']
with open('align_per_record_N5_v1.0.tsv', 'w') as f:
    f.write('# NAP-CMP-25 step 1 N5 v1.0. agreement = (AGREE + AGREE_AB) / columns_compared. Every record, then the total (not a headline).\n')
    f.write('\t'.join(H) + '\n')
    for x in rows: f.write('\t'.join(map(str, x)) + '\n')
    T = [sum(x[k] for x in rows) for k in range(3, 6 + len(CL) + 1)]
    ag = T[3] + T[4]
    f.write('\t'.join(['TOTAL', '', ''] + list(map(str, T)) + ['%d/%d = %.2f%%' % (ag, T[2], 100.0 * ag / T[2])]) + '\n')
    f.write('# check (asserted in the script): every figure of each side sits in exactly one column. AI-checked; no person has checked this by hand.\n')
with open('align_per_line_N5_v1.0.tsv', 'w') as f:
    f.write('# per blind page and line; ONLY_OURS columns are attributed to the blind line of the last blind figure before them\n')
    f.write('\t'.join(['record', 'blind_page', 'blind_line', 'blind_figures', 'columns'] + CL + ['agreement_pct']) + '\n')
    for (r, p, l), L in lines.items():
        f.write('\t'.join(map(str, [r, p, l, L['blind_figs'], L['cols']] + [L[c] for c in CL] + ['%.1f' % (100.0 * (L['AGREE'] + L['AGREE_AB']) / L['cols'])])) + '\n')
json.dump(cols_out, open('columns_N5_v1.0.json', 'w'))
print('\n'.join('\t'.join(map(str, x)) for x in rows))
