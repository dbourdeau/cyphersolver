"""How far does the alphabet limit the inferred values? Each one must stand between its nearest fixed neighbours in the book.
Control: the same inferred words dealt at random to the same numbers. The inferred words were chosen with the alphabet in view, so this shows that they fit, not that they were predicted.
Points, numerals, V.E. and the future ending 1155 (-aré) have their own place and are left out."""
import bisect, csv, pathlib, random, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
rank = lambda c: (int(c) - 8200) % 10000
plain = lambda s: re.sub('[^a-z]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
NOT = {'full stop', 'comma', 'semicolon', 'V.E.', 'aré', 'dos', 'tres', 'cuatro', 'once', 'primeras', 'quince', 'diez', 'ocho', 'sesenta', 'segundo'}   # points and numerals have their own place, 5875-5927
K = [r for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['value'] not in NOT]
fix = [(rank(r['number']), plain(r['value'])) for r in K if r['status'] == 'fixed']
best = []                                          # longest run of fixed values in alphabetical order
for i, (c, w) in enumerate(fix):
    n, j = max([(best[j][0], j) for j in range(i) if fix[j][1] <= w], default=(0, -1)); best.append((n + 1, j))
i = max(range(len(best)), key=lambda k: best[k][0]); run = []
while i >= 0:
    run.append(fix[i]); i = best[i][1]
run = run[::-1]; ranks = [c for c, _ in run]


def slot(c, w):
    p = bisect.bisect_left(ranks, c)
    lo = run[p - 1][1] if p else ''; hi = run[p][1] if p < len(run) else '~'
    return lo[:len(w)] <= w <= hi or hi.startswith(w)


if __name__ == '__main__':
    print(len(fix), 'fixed values,', len(run), 'of them in one alphabetical run')
    for name, st in (('sentence', {'alphabet and sentence'}), ('decree', {'alphabet and the text of the decrees (Gaceta, 13 July 1883)'})):
        inf = [(rank(r['number']), plain(r['value'])) for r in K if r['status'] == 'inferred' and (r['source'] in st or (name == 'sentence' and 'alphabet and sentence' in r['source']))]
        good = [w for c, w in inf if slot(c, w)]
        random.seed(1883); words = [w for _, w in inf]; res = []
        for _ in range(2000):
            random.shuffle(words); res.append(sum(slot(c, w) for (c, _), w in zip(inf, words)))
        print('inferred from the %s: %d of %d in their place; the same words dealt at random 2,000 times: mean %.1f, most %d' % (name, len(good), len(inf), sum(res) / 2000, max(res)))
        print('   not in place:', [w for _, w in inf if w not in good])
