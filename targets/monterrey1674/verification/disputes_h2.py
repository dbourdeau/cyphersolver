"""List the disputes between the two blind readings of the 27 Sep 1674 cipher (frozen phase-1 copies).
Usage: python3 -I disputes_h2.py  (run from this folder). Writes h2_disputes_v2.tsv: n, op, A tokens, A locs, B tokens, B locs."""
import re, difflib
def clean(t):
    t = t.replace('?', '')
    if re.fullmatch(r'~?\d+\^?', t): t = t.replace('^', '')
    t = t.replace('~0', '~o')
    return 'o' if t == '0' else t
def cmpk(t):
    return clean(t).replace('#inf', 'x').replace('#tl', 'f').replace('#sbar', 'f')
def toks(p):
    out = []
    for line in open(p, encoding='utf-8'):
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 4 or not re.fullmatch(r'\d+', parts[2] or '') or parts[2] == '0':
            continue
        for t in re.findall(r'\{[^}]*\}|\S+', parts[3]):
            if t.startswith('{'): out.append(('|', f'{parts[0]}{parts[1]}{parts[2]}', t)); continue
            if t in ('.', ',', '=', '-'): continue
            out.append((t, f'{parts[0]}{parts[1]}{parts[2]}', t))
    return out
A = toks('h2_readings/R_A_0927_277R.tsv'); B = toks('h2_readings/R_B_0927_277R.tsv')
ka = [cmpk(t[0]) for t in A]; kb = [cmpk(t[0]) for t in B]
sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
rows = []; agree = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal': agree += i2 - i1; continue
    rows.append((op, ' '.join(t[0] for t in A[i1:i2]), ','.join(sorted(set(t[1] for t in A[i1:i2]))) or (A[i1-1][1] if i1 else ''),
                 ' '.join(t[0] for t in B[j1:j2]), ','.join(sorted(set(t[1] for t in B[j1:j2]))) or (B[j1-1][1] if j1 else ''), i1, j1))
with open('h2_disputes_v2.tsv', 'w') as f:
    f.write('n\top\tA\tA_loc\tB\tB_loc\tA_index\tB_index\n')
    for n, r in enumerate(rows, 1): f.write('\t'.join(map(str, (n,) + r)) + '\n')
na = sum(1 for t in A if t[0] != '|'); nb = sum(1 for t in B if t[0] != '|')
print(f'A {na} B {nb} agree(identical incl. strike) {agree} dispute-blocks {len(rows)}')
