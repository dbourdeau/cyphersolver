# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# score_signcheck.py v1.1 5Dec2026 (v1.1: ids written as crop_X###.png are now read; v1.0 dropped them, so J3 set4 and set5 read as empty): score SIGNCHECK once, by PREREG_SIGNCHECK v1.0 sections 5 and 6 (fresh scorer; the
# downloaded briefs.py/common.py are data and are not run). Verdict = letter given by >= 2 of 3 judges, else split (wrong);
# a missing answer is no vote. Per call: A = disputed items with verdict == call; C = controls with verdict == true letter.
# CONFIRMED iff A >= ceil(0.8 n_d) and C >= ceil(0.9 n_c). Section rule 5.2 for sections with >= 5 sampled disputed signs.
# Run: python -I -B -X utf8 score_signcheck.py IDMAP ANSWERDIR OUTDIR
import csv, math, os, sys, collections
IDMAP, AD, OUT = sys.argv[1:4]
AI = 'AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.'
TAIL = 'The checks were done with AI tools and no person checked each record by hand.'
SETMAP = {'z': 'set2', 'y': 'set4', 'q': 'set8', 'k': 'set5', 'x': 'set7', 'u': 'set6', 'p': 'set1', 's': 'set3'}
P = 'C:/Users/macmc/MCBRATNEY LAW PTY LTD/MCBL Team - 01 - Templates & Precedents/00 - Inbox (drop anything here)/Code-Breaking-overnight_4Dec2026/5 dec - Gerlach finish job/'
R1 = P + '5 dec - SIGNCHECK judge answers round 1 v1.0 5Dec2026/5 dec - ANSWERS_sj2_%s_%s_round1.tsv'
SRC = {}
for j in 'abc':
    for s in range(1, 9):
        SRC[(j, 'set%d' % s)] = R1 % (j, 'set%d' % s)
SRC[('a', 'set1')] = P + '5 dec - SIGNCHECK judge answers re-runs v1.0 5Dec2026/5 dec - ANSWERS_sj2_a_set1_rerun.tsv'
SRC[('c', 'set5')] = P + '5 dec - SIGNCHECK judge answers re-runs v1.0 5Dec2026/5 dec - ANSWERS_sj2_c_set5_rerun.tsv'
SRC[('b', 'set2')] = P + '5 dec - SIGNCHECK J2 set2 answers v1.2 5Dec2026/5 dec - ANSWERS_J2_set2_v1.2_5Dec2026.tsv'
def norm(i):
    i = (i or '').strip()
    if i.lower().endswith('.png'): i = i[:-4]
    for suf in ('_a', '_b'):
        if i.lower().endswith(suf): i = i[:-2]
    return i[5:] if i.lower().startswith('crop_') else i
def load(p):
    out, conf = {}, {}
    if not os.path.exists(p):
        return out, conf
    for r in csv.DictReader((l for l in open(p, encoding='utf-8-sig') if l.strip() and not l.startswith('#')), delimiter='\t'):
        k = {(kk or '').strip().lower(): (v or '').strip() for kk, v in r.items()}
        out[norm(k.get('id'))] = k.get('letter', '').lower()
        conf[norm(k.get('id'))] = k.get('confidence', '')
    return out, conf
M = list(csv.DictReader((l for l in open(IDMAP, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
SEC = {('z','D'):9,('z','E'):10,('y','E'):8,('q','F'):11,('q','H'):9,('u','P1'):5,('p','M'):8,('s','P2'):5,('s','P4'):5,('s','P5'):6}
os.makedirs(OUT, exist_ok=True)
summ = [AI, '# SIGNCHECK result v1.0 5Dec2026, scored once', '']
items = open(os.path.join(OUT, 'ITEMS_SIGNCHECK_v1.0_5Dec2026.tsv'), 'w', encoding='utf-8', newline='\n')
items.write('# ' + AI + '\nid\tcall\trole\tsection\ttrue_letter\tJ1\tJ2\tJ3\tverdict\tcorrect\n')
judge_rows = []
for call in 'zyqkxups':
    st = SETMAP[call]
    A_ = {j: load(SRC[(j, st)]) for j in 'abc'}
    rows = [r for r in M if r['call'] == call]
    dis = [r for r in rows if r['role'] == 'disputed']; ctl = [r for r in rows if r['role'] != 'disputed']
    def verdict(i):
        v = [A_[j][0].get(i, '') for j in 'abc']
        c = collections.Counter(x for x in v if x)
        top = [l for l, n in c.items() if n >= 2]
        return v, (top[0] if top else 'split')
    A = 0; C = 0; secagree = collections.Counter(); seccount = collections.Counter(); conf = collections.Counter()
    confus = collections.Counter()
    for r in rows:
        v, vd = verdict(r['id'])
        ok = (vd == call) if r['role'] == 'disputed' else (vd == r['true_letter'])
        if r['role'] == 'disputed':
            A += ok; seccount[r['section']] += 1; secagree[r['section']] += ok
        else:
            C += ok; confus[(r['true_letter'], vd)] += 1
        items.write('\t'.join([r['id'], call, r['role'], r['section'], r['true_letter'], *[x or '-' for x in v], vd, str(ok)]) + '\n')
    nd, nc = len(dis), len(ctl); An, Cn = math.ceil(0.8 * nd - 1e-9), math.ceil(0.9 * nc - 1e-9)
    conf_ok = A >= An and C >= Cn
    reason = '' if conf_ok else (' (controls failed)' if C < Cn else ' (disputed signs not seen as %s)' % call)
    summ.append('## call %s (%s)' % (call, st))
    summ.append('- disputed n_d = %d: A = %d (need %d); controls n_c = %d: C = %d (need %d) -> **%s**%s' % (nd, A, An, nc, C, Cn, 'CONFIRMED' if conf_ok else 'NOT CONFIRMED', reason))
    for j in 'abc':
        ans, cf = A_[j]
        got = sum(1 for r in rows if ans.get(r['id']))
        agree = sum(1 for r in rows if ans.get(r['id']) and ans.get(r['id']) == verdict(r['id'])[1])
        cc = collections.Counter(cf.get(r['id'], '') for r in rows if ans.get(r['id']))
        judge_rows.append((call, 'J%d' % ('abc'.index(j) + 1), got, len(rows), agree, dict(cc)))
        summ.append('- J%d: answered %d/%d; agrees with verdict %d; confidence %s' % ('abc'.index(j) + 1, got, len(rows), agree, ', '.join('%s:%d' % kv for kv in sorted(cc.items()))))
    for s in sorted(seccount):
        n = seccount[s]; a = secagree[s]
        if (call, s) in SEC:
            need = math.ceil(0.8 * n - 1e-9); keep = conf_ok and a >= need
            summ.append('- section %s: %d/%d = %.0f%% (need %d) -> section rule %s' % (s, a, n, 100.0 * a / n, need, 'MET: keeps the call' if keep else ('agreement met, but the call is NOT CONFIRMED: loses the call' if a >= need else 'NOT MET: loses the call')))
        else:
            summ.append('- section %s: %d/%d (under 5 sampled; takes the call outcome: %s)' % (s, a, n, 'keeps' if conf_ok else 'loses'))
    summ.append('- control confusion (true -> verdict): ' + ', '.join('%s->%s %d' % (t, v, n) for (t, v), n in sorted(confus.items())))
    summ.append('')
items.close()
summ.append(TAIL)
open(os.path.join(OUT, 'RESULT_SIGNCHECK_v1.0_5Dec2026.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(summ) + '\n')
print('\n'.join(summ))
