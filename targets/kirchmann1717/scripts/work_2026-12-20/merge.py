"""merge.py: merge readings A/ and B/ page by page (same rule as targets/kirchmann1717/verify.py merge()):
agree -> value; one reader doubtful {a|b} and the other's sure value among the options -> that value;
otherwise {union} (a doubt for settlement on the image); unmatched -> {?}.
Writes merged/<page>_merged.tsv (run_no, page, anchor_words, numbers, notes) and merged/DISAGREE.tsv.
Runs are the stretches of groups between clear words (A's line structure)."""
import difflib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
PAGES = '0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R'.split()

def items(path):
    """yield ('clear', text) or ('tok', token, lineno) in reading order"""
    out = []
    for ln, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if line.startswith('#'): continue
        line = line.split('||')[0]
        for m in re.finditer(r'<[^>]*>|\{[^}]*\}|\S+', line):
            t = m.group(0)
            if t.startswith('<'): out.append(('clear', t[1:-1], ln))
            elif t in ('|',) or t.startswith('('): continue
            else: out.append(('tok', t, ln))
    return out

def opts(t):
    if t.startswith('{'): return set(t[1:-1].split('|'))
    return {t}
def doubtful(t): return t.startswith('{')

def merge_page(p):
    A = items(H / 'A' / (p + '.txt')); B = items(H / 'B' / (p + '.txt'))
    a = [x[1] for x in A if x[0] == 'tok']; b = [x[1] for x in B if x[0] == 'tok']
    out = list(a); dis = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == 'equal': continue
        if op == 'insert':
            dis.append((p, i1, '-', ' '.join(b[j1:j2]), 'B only')); continue
        for k in range(i1, i2):
            m = j1 + (k - i1); bb = b[m] if (op == 'replace' and m < j2) else None
            x = a[k]
            if bb is None: out[k] = '{%s|?}' % x.strip('{}'); dis.append((p, k, x, '', 'A only')); continue
            if doubtful(x) and not doubtful(bb) and bb in opts(x): out[k] = bb; continue
            if doubtful(bb) and not doubtful(x) and x in opts(bb): out[k] = x; continue
            u = opts(x) | opts(bb)
            if len(u) > 1:
                out[k] = '{' + '|'.join(sorted(u)) + '}'; dis.append((p, k, x, bb, 'differ'))
            else: out[k] = x
        if op == 'replace' and (j2 - j1) > (i2 - i1):
            dis.append((p, i2, '-', ' '.join(b[j1 + (i2 - i1):j2]), 'B extra'))
    # runs
    runs, cur, anchor, ti = [], [], '', 0
    for x in A:
        if x[0] == 'clear':
            if cur: runs.append((anchor, cur)); cur = []
            anchor = x[1]
        else:
            cur.append(out[ti]); ti += 1
    if cur: runs.append((anchor, cur))
    return runs, dis, len(a), len(b)

if __name__ == '__main__':
    od = H / 'merged'; od.mkdir(exist_ok=True); alld = []
    for p in PAGES:
        runs, dis, na, nb = merge_page(p)
        with open(od / (p + '_merged.tsv'), 'w', encoding='utf-8') as f:
            f.write('run_no\tpage\tanchor_words\tnumbers\tnotes\n')
            for i, (an, toks) in enumerate(runs, 1):
                f.write('%d\t%s\t%s\t%s\t\n' % (i, p, an[-60:], ' '.join(toks)))
        nd = sum(1 for r in runs for t in r[1] if t.startswith('{'))
        print('%s A %d B %d doubtful-after-merge %d disagreements %d' % (p, na, nb, nd, len(dis)))
        alld += dis
    with open(od / 'DISAGREE.tsv', 'w') as f:
        f.write('page\tA_index\tA\tB\tkind\n')
        for d in alld: f.write('\t'.join(map(str, d)) + '\n')
    print('total disagreements', len(alld))
