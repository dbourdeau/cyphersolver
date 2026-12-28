"""What the solver of pattern_solver.py finds where there is no German: the signs of a line shuffled over the same word lengths.
Also: how often the top answer of the positive control is right, by its lead over the second answer. python negative_control.py N"""
import sys, json, os, random
import pattern_solver as ps
sys.stdout.reconfigure(encoding='utf-8'); n = int(sys.argv[1]); S = ps.Solver(); out = {}
for name in ('lichtenthal77', 'heidelberg844_free33'):
    ws = ps.LINES[name]; base = S.solve(ws)[0][1]; rnd = random.Random(7); sc = []
    for _ in range(n):
        l = list(''.join(ws)); rnd.shuffle(l); it = iter(l); enc = [''.join(next(it) for _ in w) for w in ws]
        r = S.solve(enc, beam=1500, top=1)
        if r: sc.append((round(r[0][1], 2), ' '.join(r[0][0])))
    sc.sort(reverse=True); better = sum(s >= base for s, _ in sc)
    out[name] = {'shuffles': n, 'with_any_solution': len(sc), 'as_good_or_better': better, 'real_line_score': round(base, 2), 'best_shuffles': sc[:5]}
    print(name, out[name])
for name in ('lichtenthal77', 'heidelberg844'):
    p = os.path.join(ps.HERE, f'control_{name}.json'); rows = json.load(open(p, encoding='utf-8'))['rows']
    for lo, hi in ((0, 1), (1, 3), (3, 5), (5, 99)):
        x = [r for r in rows if r['margin'] is not None and lo <= r['margin'] < hi]
        if x: print(name, 'lead', lo, '-', hi, ':', sum(r['words_right'] == 7 for r in x), 'of', len(x), 'lines wholly right')
json.dump(out, open(os.path.join(ps.HERE, 'negative_control.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
