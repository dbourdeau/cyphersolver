"""Group-by-group comparison of a first and a blind second transcription.
usage: python3 -I compare.py <first.txt> <second.txt> <out.md>
Number comparison strips ?, ^, ~ and under-letters; under-letters compared separately.
Lines matched by label (e.g. s334R01); catchword lines (CW) included.
"""
import sys, re, difflib

def load(p):
    lines = {}
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#') or ln.startswith('['):
            continue
        ln = re.sub(r'\{[^}]*\}', ' ', ln)
        parts = ln.split()
        if len(parts) < 2: continue
        lab, toks = parts[0], parts[1:]
        toks = [t for t in toks if not re.fullmatch(r'-+|_\+', t)]
        toks = [t for t in toks if not (t.startswith('{') or t.endswith('}'))]
        lines[lab] = toks

    return lines

def num(t):
    t = re.sub(r'_[a-z]+', '', t)
    return re.sub(r'[?^~.]', '', t)

def ul(t):
    m = re.search(r'_([a-z]+)', t)
    return m.group(1) if m else ''

a, b = load(sys.argv[1]), load(sys.argv[2])
labs = sorted(set(a) | set(b))
tot_a = sum(len(v) for v in a.values()); tot_b = sum(len(v) for v in b.values())
agree = sub = ins = dele = ul_diff = 0
rows = []
for lab in labs:
    A, B = a.get(lab, []), b.get(lab, [])
    na, nb = [num(t) for t in A], [num(t) for t in B]
    sm = difflib.SequenceMatcher(a=na, b=nb, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            agree += i2 - i1
            for k in range(i2 - i1):
                if ul(A[i1+k]) != ul(B[j1+k]):
                    ul_diff += 1
                    rows.append(f'| {lab} | under-letter | {A[i1+k]} | {B[j1+k]} |')
        elif op == 'replace':
            n = min(i2 - i1, j2 - j1)
            sub += n
            ins += max(0, (j2 - j1) - n); dele += max(0, (i2 - i1) - n)
            rows.append(f'| {lab} | differ | {" ".join(A[i1:i2])} | {" ".join(B[j1:j2])} |')
        elif op == 'delete':
            dele += i2 - i1
            rows.append(f'| {lab} | only first | {" ".join(A[i1:i2])} | |')
        elif op == 'insert':
            ins += j2 - j1
            rows.append(f'| {lab} | only second | | {" ".join(B[j1:j2])} |')
only_a = [l for l in labs if l not in b]; only_b = [l for l in labs if l not in a]
pct = 100 * agree / tot_a if tot_a else 0
out = open(sys.argv[3], 'w', encoding='utf-8')
out.write(f'# Blind comparison\n\nfirst: {sys.argv[1]}\nsecond: {sys.argv[2]}\n\n')
out.write(f'- groups first: {tot_a}; groups second: {tot_b}\n')
out.write(f'- number agreement: {agree} / {tot_a} = {pct:.1f}% of first-reading groups\n')
out.write(f'- substituted: {sub}; only in first: {dele}; only in second: {ins}\n')
out.write(f'- under-letter differences on agreeing groups: {ul_diff}\n')
out.write(f'- line labels only in first: {only_a}\n- line labels only in second: {only_b}\n\n')
out.write('| line | kind | first | second |\n|---|---|---|---|\n' + '\n'.join(rows) + '\n')
out.close()
print(f'{sys.argv[2]}: agree {agree}/{tot_a} = {pct:.1f}%  sub {sub} only1 {dele} only2 {ins} ul {ul_diff} labels1 {len(only_a)} labels2 {len(only_b)}')
