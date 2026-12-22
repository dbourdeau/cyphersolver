import random, solver, kwsearch, double, time
pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]
words = [w.strip() for w in open('/usr/share/dict/words') if w.strip().isalpha() and 5 <= len(w.strip()) <= 11]
rng = random.Random(1808 + 13)
hits = 0
for i in range(5):
    wa, wb = rng.choice(words), rng.choice(words)
    ka, kb = kwsearch.layout(wa), kwsearch.layout(wb)
    pt = pts[i] + pts[(i+3) % 10]
    b1, b2 = pt[:57], pt[57:90]
    enc = lambda b: solver.apply(kb, solver.apply(ka, b))
    t = time.time()
    gs, best = double.run([enc(b1), enc(b2)], 60, 50 + i)
    ok = bool(best) and best[0][3][0] == b1 and best[0][3][1] == b2
    hits += ok
    print(i, wa, wb, ok, 'gen %.3f' % gs, ('%.3f %s %s' % best[0][:3]) if best else 'none', '%.0fs' % (time.time() - t))
print('RECALL', hits, '/ 5')
