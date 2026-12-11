"""slips_I.py: list every doubt-marked sign of the frozen first-pass batch I BLIND.tsv (doubts_I.tsv), tie every letter the
first-pass judge marked E or N to the blind sign it came from (slips_I.tsv), and list the judged-N units with no letter
token (unknown_I.tsv: BLIND '[...]', '[...2]' and '#').
I judge markup (JUDGE_NOTES): [x] = E letter, *word = every letter of the word N (to the next space or line end), _ / # = N unit.
Mapping (as doubts_slips_D.py): per line the judge's letters with marks stripped equal the key_v2 decode letters (I_v2.tsv; the
judge saw the key_v2 decode); judged letter k = k-th lettered sign of the line. Checks: per line E and N equal the judge's columns.
idx = 0-based index among lettered sign tokens of the line (dividers , = ; : . and {..} [..] # not counted), as apply_F.py.
Usage: python3 -I slips_I.py"""
import re, collections
W = '/home/claude/gsp/I'
NL = {',', '=', ';', ':', '.', '#'}
rows = [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv', encoding='utf-8')][1:]
rows = [r + [''] * (5 - len(r)) for r in rows if any(x.strip() for x in r)]
# doubts
dout = []
for r in rows:
    toks = [t for t in r[2].split() if not (t in NL or t.startswith('{') or t.startswith('['))]
    for i, t in enumerate(toks):
        if t.endswith('?'):
            dout.append([r[0], r[1], str(i), t, r[4]])
open(f'{W}/doubts_I.tsv', 'w', encoding='utf-8').write('page\tline\tidx\ttoken\treader_note\n' + '\n'.join('\t'.join(x) for x in dout) + '\n')
dec = {}
for l in open(f'{W}/I_v2.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) >= 4: dec[(f[0], f[1])] = [s.split(':')[:2] for s in f[3].split()]
blind = {(r[0], r[1]): r for r in rows}
sl, unk, bad, tot = [], [], [], [0, 0]
for l in open(f'{W}/first_pass/judge/judge.tsv', encoding='utf-8').read().split('\n')[1:]:
    j = l.split('\t')
    if len(j) < 6: continue
    page, ln, seg = j[0].replace('p.', ''), j[1], j[2]
    st, mode = [], 'S'
    for c in seg:
        if c == '[': mode = 'E'
        elif c == ']': mode = 'S'
        elif c == '*': mode = 'B'
        elif c == ' ' and mode == 'B': mode = 'S'
        elif c.isalpha(): st.append((c, 'N' if mode == 'B' else mode))
        elif c in '_#': st.append((c, 'N'))
    letters = [x for x in st if x[0] not in '_#']
    signs = dec[(page, ln)]
    if ''.join(c for c, m in letters) != ''.join(s[1] for s in signs):
        bad.append((page, ln)); print('MISMATCH', page, ln, seg); continue
    nE = sum(m == 'E' for c, m in st); nN = sum(m == 'N' for c, m in st)
    if (nE, nN) != (int(j[4]), int(j[5])): print('COUNT', page, ln, seg, nE, j[4], nN, j[5])
    tot[0] += nE; tot[1] += nN
    for k, ((c, m), s) in enumerate(zip(letters, signs)):
        if m in 'EN':
            sl.append([page, ln, str(k), s[0], c, m, seg])
    # unknown units: position = number of lettered signs before it
    k = 0; btoks = blind[(page, ln)][2].split()
    for t in btoks:
        if t.startswith('[...') or t == '#':
            unk.append([page, ln, str(k), t, seg])
        elif not (t in NL or t.startswith('{') or t.startswith('[')):
            k += 1
open(f'{W}/slips_I.tsv', 'w', encoding='utf-8').write('page\tline\tidx\tlabel\tdecoded\tkind\tjudge_line\n' + '\n'.join('\t'.join(x) for x in sl) + '\n')
open(f'{W}/unknown_I.tsv', 'w', encoding='utf-8').write('page\tline\tbefore_sign_index\ttoken\tjudge_line\n' + '\n'.join('\t'.join(x) for x in unk) + '\n')
print(len(dout), 'doubt-marked signs;', len(sl), 'slip signs', collections.Counter(x[5] for x in sl), '; unknown tokens', len(unk),
      '; judge E,N total', tot, '; mismatch lines', bad)
