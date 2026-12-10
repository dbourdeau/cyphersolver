"""Repeat-structure test on the Book XVII shape transcription against undotted Arabic (rasm), with noise models."""
import collections, glob, random, re, statistics as st, sys
ALIAS = {'O[inv-tri]': 'W', 'O[Tf-l]': 'FL', 'O[Tf]': 'FR', 'O[Lb]': 'VL', 'O[Pi]': 'P', 'O[cross]': 'CR', 'O[H]': 'HH', 'O[Ch]': 'O[che]'}
def load(dots=False):
    lines = []
    for f in sorted(glob.glob('targets/sacromonte17/transcription_*.txt')):
        for l in open(f, encoding='utf-8'):
            if '\t' not in l: continue
            t = [x.replace('?', '') for x in l.split('\t')[1].split() if x not in ('[gap]', '[hole]', '#')]
            t = [ALIAS.get(x, x) for x in t]
            if not dots: t = [ALIAS.get(re.sub(r"[.:'\"^]", '', x), re.sub(r"[.:'\"^]", '', x)) for x in t]
            lines.append(t)
    return lines
def rep(s, k):
    g = collections.Counter(tuple(s[i:i + k]) for i in range(len(s) - k + 1)); return sum(v for v in g.values() if v > 1)
RASM = {**{c: 'B' for c in 'بتثنيىئ'}, **{c: 'J' for c in 'جحخ'}, **{c: 'D' for c in 'دذ'}, **{c: 'R' for c in 'رز'}, **{c: 'S' for c in 'سش'},
        **{c: 'C' for c in 'صض'}, **{c: 'T' for c in 'طظ'}, **{c: 'E' for c in 'عغ'}, **{c: 'F' for c in 'فق'}, **{c: 'A' for c in 'اأإآ'},
        'ك': 'K', 'ل': 'L', 'م': 'M', 'ه': 'H', 'ة': 'H', 'و': 'W', 'ؤ': 'W'}
if __name__ == '__main__':
    toks = [t for l in load() for t in l]; n = len(toks)
    ar = [RASM[c] for c in open('lang/corpora/ar-umari-tarif.txt', encoding='utf-8').read() if c in RASM]
    c = collections.Counter(toks)
    print('signs', n, 'types', len(c), c.most_common(12))
    print('cipher    rep3 %d rep4 %d rep5 %d' % tuple(rep(toks, k) for k in (3, 4, 5)))
    def avg(f, N=30): r = [f() for _ in range(N)]; return tuple(st.mean(x[i] for x in r) for i in range(3))
    print('shuffle   rep3 %.0f rep4 %.0f rep5 %.0f' % avg(lambda: [rep(random.sample(toks, n), k) for k in (3, 4, 5)]))
    for p in (0, .15, .3, .45):
        def f():
            o = random.randrange(len(ar) - n); s = [x if random.random() > p else random.choice('BJDRSCTEFAKLMHW') for x in ar[o:o + n]]
            return [rep(s, k) for k in (3, 4, 5)]
        print('Arabic %2d%% err rep3 %.0f rep4 %.0f rep5 %.0f' % ((p * 100,) + avg(f, 10)))
