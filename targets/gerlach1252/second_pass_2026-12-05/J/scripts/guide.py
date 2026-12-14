"""guide.py <page> <lines...>: print BLIND tokens per line with word numbers, marking doubts (?) and slip signs (*)"""
import sys
W='/home/claude/gsp/J'
sl = {}
for l in open(f'{W}/slips_J.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 5: sl.setdefault((f[0], f[1]), set()).add(int(f[2]))
dec = {}
for l in open(f'{W}/J_v31.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 3: dec[(f[0], f[1])] = f[2]
for l in open(f'{W}/first_pass/BLIND.tsv').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) < 3 or f[0] != sys.argv[1] or (len(sys.argv) > 2 and f[1] not in sys.argv[2:]): continue
    out = []; k = 0
    for t in f[2].split():
        b = t.rstrip('?')
        if t in (',', '=', ';', ':', '.') or t.startswith('{'): out.append(t); continue
        if t == '#': out.append('#'); continue
        m = k in sl.get((f[0], f[1]), ()); out.append((f'[{k}]' if (m or '?' in t) else '') + t + ('*' if m else '')); k += 1
    flag = '' if ('?' in f[2] or (f[0], f[1]) in sl) else '   (clean)'
    print(f[1], ' '.join(out), '|', dec[(f[0], f[1])], '|', f[4] if len(f) > 4 else '', flag)
