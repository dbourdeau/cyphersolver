"""Apply SETTLE_RULE_bare.md: settled = reader A's sequence where A and B agree; at each differing place the third blind
call settles it if it equals A's or B's normalised reading; otherwise the place is open [?A|B].
Usage: apply_calls.py A.tsv B.tsv letter calls.tsv OUT_settled.tsv OUT_decisions.tsv"""
import sys, difflib, importlib.util, re
spec = importlib.util.spec_from_file_location('c', 'compare_lib.py'); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
A, B = c.load(sys.argv[1]), c.load(sys.argv[2]); L = sys.argv[3]
calls = {}
for l in list(open(sys.argv[4], encoding='utf-8'))[1:]:
    f = l.rstrip('\n').split('\t')
    if len(f) >= 2: calls[f[0]] = (f[1].strip(), f[2] if len(f) > 2 else '')
def nseq(s): return ' '.join(c.norm(t) for t in s.split() if t.replace('?', '') not in ('', ',', '.', ':', ';')) if s not in ('-', '') else '-'
lines = {}; dec = ['id\tpage\tline\tA\tB\tcall\tdecision\tnote']; n = 0; stats = {'A': 0, 'B': 0, 'open': 0}
for pg in sorted(set(A) | set(B)):
    a, b = A.get(pg, []), B.get(pg, [])
    sm = difflib.SequenceMatcher(None, [x[3] for x in a], [x[3] for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for x in a[i1:i2]: lines.setdefault((pg, x[0]), []).append(x[3])
            continue
        n += 1; pid = f'{L}-{n:02d}'
        av = ' '.join(x[3] for x in a[i1:i2]) or '-'; bv = ' '.join(x[3] for x in b[j1:j2]) or '-'
        call, note = calls.get(pid, ('??', 'no call'))
        cv = nseq(call) if call not in ('??', '[lost]') else call
        if cv == av: d = av; stats['A'] += 1
        elif cv == bv: d = bv; stats['B'] += 1
        else: d = f'[?{av.replace(" ", "_")}|{bv.replace(" ", "_")}]'; stats['open'] += 1
        ln = a[i1][0] if i1 < len(a) else (a[-1][0] if a else b[j1][0])
        if d != '-': lines.setdefault((pg, ln), []).extend(d.split() if not d.startswith('[?') else [d])
        dec.append(f'{pid}\t{pg}\t{ln}\t{av}\t{bv}\t{call}\t{d}\t{note}')
out = ['image\tside\tline\tcontent']
for (pg, ln) in sorted(lines, key=lambda k: (int(re.match(r'\d+', k[0]).group()), k[0][-1] == 'R', k[1])):
    out.append(f'{pg[:-1]}\t{pg[-1]}\t{ln}\t{" ".join(lines[(pg, ln)])}')
open(sys.argv[5], 'w').write('\n'.join(out) + '\n'); open(sys.argv[6], 'w').write('\n'.join(dec) + '\n')
print(L, n, 'places:', stats)
