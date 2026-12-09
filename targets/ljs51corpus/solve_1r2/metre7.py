# As metre5, with realistic limits on a freed word: no more syllables than letters (al- and the b of bil- do not count),
# and up to three words freed together.
import itertools, collections, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import metre5 as M5
M4 = M5.M4
def free(i):
    n = M5.NL[i]
    if i == 5: S = M4.word_scans('ال' + '.' * 5, wasl=True); cap = 6
    else: S = M4.word_scans('.' * n); cap = n
    return {x for x in S if len(x[0]) <= cap}
ids = [0, 1, 2, 3, 4, 5, 6, 8]
for k in (1, 2, 3):
    print('freed together: %d' % k)
    for c in itertools.combinations(ids, k):
        S = M5.FIX[:]
        for i in c: S[i] = free(i)
        r = M5.test(S)
        if r:
            need = collections.Counter(tuple(h[i] for i in c) for _, _, h in r)
            print('  words %s (%s): scans; freed words must scan as %s' % ('+'.join(str(i + 1) for i in c), ' , '.join(M5.NAMES[i] for i in c), ' | '.join('+'.join(x) for x in list(need)[:6])))
    print('  (others: no)')
