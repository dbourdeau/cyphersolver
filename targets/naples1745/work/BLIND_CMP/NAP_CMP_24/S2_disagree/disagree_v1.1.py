# NAP-CMP-24 step 2 v1.1 (from NAP-CMP-23 disagree_v1.0.py, unchanged logic): every disagreement (DIFFER, ONLY_OURS, ONLY_BLIND) with place and verdict (method s.5). No image opened; no decoded word written.
# python3 -I disagree_v1.1.py -> disagreements_v1.1.tsv, verdict_summary_v1.1.tsv
import sys, os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'S1_align')); import nap
C = json.load(open('../S1_align/columns_v1.1.json'))
F = json.load(open('../PRIVATE_KEY/S3_blind_decode/word_reads_flags_v1.1.json'))
def flag(rec, side, page, k, maxk=100000):
    f = F.get('%s|%s|%s|%d' % (rec, side, page, k))
    if f is not None: return f
    # a figure in no word (terminator, stop mark): both neighbouring words must read
    prev = next_ = None
    for j in range(k - 1, max(-1, k - 6), -1):
        v = F.get('%s|%s|%s|%d' % (rec, side, page, j))
        if v is not None: prev = v; break
    for j in range(k + 1, k + 6):
        v = F.get('%s|%s|%s|%d' % (rec, side, page, j))
        if v is not None: next_ = v; break
    vals = [v for v in (prev, next_) if v is not None]
    return all(vals) if vals else None
rows = []; summ = collections.OrderedDict()
for rec in nap.ORDER:
    cols = C[rec]['cols']; role = nap.REC[rec][5]
    lasto = lastb = None
    S = summ.setdefault(rec, collections.Counter())
    for k, c in enumerate(cols):
        o, b = c['o'], c['b']
        if c['cls'] not in ('DIFFER', 'ONLY_OURS', 'ONLY_BLIND'):
            if o: lasto = o
            if b: lastb = b
            continue
        # place
        if b: bp, bl, bpos = b[3], b[4], str(b[5])
        else:
            ref = lastb; nb = next((x['b'] for x in cols[k + 1:] if x['b']), None)
            ref = ref or nb
            bp, bl, bpos = (ref[3], ref[4], ('after %d' % ref[5]) if lastb else ('before %d' % ref[5])) if ref else ('-', '-', '-')
        if o: op, ol, opos = o[2], o[3], str(o[4])
        else:
            ref = lasto; no = next((x['o'] for x in cols[k + 1:] if x['o']), None)
            ref = ref or no
            op, ol, opos = (ref[2], ref[3], ('after %d' % ref[4]) if lasto else ('before %d' % ref[4])) if ref else ('-', '-', '-')
        ours = o[0] if o else '-'
        bl_sym = ('[%s]' % '|'.join(b[2])) if (b and b[2]) else (b[0] if b else '-')
        # verdict
        if c['doubled']:
            verdict = 'our slip' if c['doubled'] == 'o' else 'blind slip'; basis = 'doubled run (presumed; the page may truly repeat)'
        else:
            ro = flag(rec, 'o', o[2], o[5]) if o else (flag(rec, 'o', lasto[2], lasto[5]) if lasto else None)
            rb = flag(rec, 'b', b[3], b[6]) if b else (flag(rec, 'b', lastb[3], lastb[6]) if lastb else None)
            if ro is True and rb is False: verdict, basis = 'blind slip', 'decode, probable'
            elif ro is False and rb is True: verdict, basis = 'our slip', 'decode, probable'
            else: verdict, basis = "can't tell", 'decode: both words read' if (ro and rb) else ("decode: neither word reads" if (ro is False and rb is False) else 'no word to test')
            if role == 'training' and verdict != "can't tell": basis += '; training letter: biased towards ours'
        S[verdict] += 1; S[c['cls']] += 1
        rows.append([rec, bp, bl, bpos, op, ol, opos, ours, bl_sym, c['cls'], 'y' if (b and b[1]) else '', 'y' if (o and o[1]) else '', verdict, basis])
        if o: lasto = o
        if b: lastb = b
with open('disagreements_v1.1.tsv', 'w') as f:
    f.write('# NAP-CMP-24 step 2 v1.1 (from NAP-CMP-23 disagree_v1.0.py, unchanged logic). One row per DIFFER / ONLY_OURS / ONLY_BLIND column. Positions are 1-based figure indexes in the line (figures only).\n')
    f.write('# Verdicts are by rule (method s.5), not by image. AI-checked; no person has checked this by hand.\n')
    f.write('\t'.join(['record', 'blind_page', 'blind_line', 'blind_pos', 'our_page', 'our_line', 'our_pos', 'ours', 'blind', 'class', 'blind_doubt', 'our_doubt', 'verdict', 'basis']) + '\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
V = ['our slip', 'blind slip', "can't tell"]
with open('verdict_summary_v1.1.tsv', 'w') as f:
    f.write('\t'.join(['record', 'disagreements', 'DIFFER', 'ONLY_OURS', 'ONLY_BLIND'] + V) + '\n')
    T = collections.Counter()
    for rec, S in summ.items():
        n = S['DIFFER'] + S['ONLY_OURS'] + S['ONLY_BLIND']; assert n == sum(S[v] for v in V)
        f.write('\t'.join(map(str, [rec, n, S['DIFFER'], S['ONLY_OURS'], S['ONLY_BLIND']] + [S[v] for v in V])) + '\n'); T.update(S)
    n = T['DIFFER'] + T['ONLY_OURS'] + T['ONLY_BLIND']
    f.write('\t'.join(map(str, ['TOTAL', n, T['DIFFER'], T['ONLY_OURS'], T['ONLY_BLIND']] + [T[v] for v in V])) + '\n')
print(open('verdict_summary_v1.1.tsv').read()); print(len(rows), 'rows')
