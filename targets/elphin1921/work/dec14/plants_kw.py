import random, solver, kwsearch
pts = [l.strip() for l in open('../nenagh1921/plants.txt') if l.strip()]
words = [w.strip() for w in open('/usr/share/dict/words') if w.strip().isalpha() and 5 <= len(w.strip()) <= 11]
rng = random.Random(811)
hits = 0
for i in range(10):
    kw = rng.choice(words); k = kwsearch.layout(kw)
    pt = pts[i] + pts[(i+1) % 10]
    b1, b2 = pt[:57], pt[57:90]
    c1, c2 = solver.apply(k, b1), solver.apply(k, b2)
    res = kwsearch.search(words, [c1, c2])
    ok = res[0][2] == k; hits += ok
    print(i, kw, ok, '%.3f' % res[0][0], res[0][1][:2])
print('RECALL', hits, '/ 10')
