"""Decode both notes with the dotted abjad digits and test the readings against every other date.
Rule: digit = abjad value, no dot units, one dot tens, two dots hundreds. Usage: python check.py"""
import os, random, itertools
H = os.path.dirname(os.path.abspath(__file__))
V = dict(zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ', [*range(1, 10), *range(10, 100, 10), *range(100, 1001, 100)]))
INV = {v: k for k, v in V.items()}
def sign(ch):
    s = str(V[ch]); return int(s[0]), len(s) - 1
def load():
    out = {}
    for l in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k, t = l.rstrip('\n').split('\t')
        out[k] = [(None, None) if x == '#' else (int(x[0]), {'': 0, '.': 1, ':': 2}[x[1:]]) for x in t.split() if x not in '|/']
    return out
R = {'f157a': 'بتاريخسابعرجبسنتستعشوتسعمايه', 'f2a': 'ستعشتسعمايه'}
U = {1: ['احدي', 'احد', 'واحد'], 2: ['اثنين', 'اثني', 'اثنتين', 'اثنتي'], 3: ['ثلاث', 'ثلث'], 4: ['اربع'], 5: ['خمس'], 6: ['ست'], 7: ['سبع'], 8: ['ثمان', 'ثماني'], 9: ['تسع']}
T = {2: ['عشرين'], 3: ['ثلاثين', 'ثلثين'], 4: ['اربعين'], 5: ['خمسين'], 6: ['ستين'], 7: ['سبعين'], 8: ['ثمانين'], 9: ['تسعين']}
HU = {8: ['ثمانمايه', 'ثمانمايه'.replace('ا', '', 1)], 9: ['تسعمايه'], 10: ['الف']}
def years():
    for h, hw in HU.items():
        for t in range(10):
            for u in range(10):
                if t == 0: parts = U.get(u, [''])
                elif t == 1: parts = ['عشر', 'عشره', 'عش'] if u == 0 else [a + b for a in U[u] for b in ('عشر', 'عشره', 'عش')]
                else: parts = T[t] if u == 0 else [a + 'و' + b for a in U[u] for b in T[t]]
                for p in parts:
                    for w in ('و', ''):
                        for x in hw: yield h * 100 + t * 10 + u, (p + w if p else '') + x
DAY = ['اول', 'مستهل', 'غره', 'ثاني', 'ثالث', 'رابع', 'خامس', 'سادس', 'سابع', 'ثامن', 'تاسع', 'عاشر', 'حاديعشر', 'ثانيعشر', 'ثالثعشر', 'رابععشر', 'خامسعشر', 'سادسعشر', 'سابععشر', 'ثامنعشر', 'تاسععشر', 'عشرين', 'منتصف', 'سلخ']
DAY += [a + 'عشرين' for a in DAY[3:11]]
MON = ['محرم', 'المحرم', 'صفر', 'ربيعالاول', 'ربيعالاخر', 'ربيعالثاني', 'جماديالاول', 'جماديالاولي', 'جماديالاخر', 'جماديالاخره', 'جماديالثاني', 'رجب', 'شعبان', 'رمضان', 'شوال', 'ذيالقعده', 'ذيالحجه']
def dist(a, b):  # edit distance on digits only; '#' matches anything
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x is not None and x != y)))
        p = q
    return p[-1]
if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    D = load(); rnd = random.Random(1)
    for k, sg in D.items():
        ex = [sign(c) for c in R[k]]; assert len(ex) == len(sg), (len(ex), len(sg))
        vis = [i for i, s in enumerate(sg) if s[0]]
        dg = sum(sg[i][0] == ex[i][0] for i in vis); ok = [i for i in vis if sg[i] == ex[i]]
        raw = ''.join('#' if not s[0] else INV.get(s[0] * 10 ** s[1], '?') for s in sg)
        n = len(vis); dots = [sg[i][1] for i in vis]; want = [ex[i][1] for i in vis]; hits = len(ok); c = 0; N = 50000
        for _ in range(N):
            rnd.shuffle(dots); c += sum(a == b for a, b in zip(dots, want)) >= hits
        print(f'{k}: by the rule {raw}\n   reading {R[k]}; digits {dg}/{n}, digits and dots {hits}/{n}; off: ' +
              ', '.join(f'{i+1}{R[k][i]}({sg[i][1]} for {ex[i][1]})' for i in vis if i not in ok) + f'; dots shuffled reach {hits}: {c}/{N}')
    x = [s[0] for s in D['f157a']]; x[5] = 9
    print('with the 6th sign taken as 9, as its shape suggests: digits', sum(a == sign(c)[0] for a, c in zip(x, R['f157a'])), 'of 28')
    b = [s[0] for s in D['f2a']][:8]; Z = {}
    for y, w in years():
        q = [sign(c)[0] for c in w]; e = sum(i >= len(q) or q[i] != d for i, d in enumerate(b)); Z[y] = min(e, Z.get(y, 99))
    print('f. 2a, only the 8 clear digits against the start of each year: misses', sorted((v, k) for k, v in Z.items())[:5])
    print('years 800-1000 nearest to f. 2a by digits:')
    Y = sorted({(dist([s[0] for s in D['f2a']], [sign(c)[0] for c in w]), y, w) for y, w in years()}); 
    for q in Y[:6]: print('  ', *q)
    a = [s[0] for s in D['f157a']]
    print('year part of f. 157a (last 13 signs):')
    for q in sorted({(dist(a[-13:], [sign(c)[0] for c in w]), y, w) for y, w in years()})[:6]: print('  ', *q)
    print('day and month, signs 7-13 of f. 157a:')
    S = sorted({(dist(a[6:13], [sign(c)[0] for c in d + m]), d + ' ' + m) for d in DAY for m in MON}); print('  ', len(S), 'tried')
    for q in S[:6]: print('  ', *q)
    base = [0] * 9
    for _ in range(300):
        x = a[6:13]; rnd.shuffle(x); base[min(8, min(dist(x, [sign(c)[0] for c in d + m]) for d in DAY for m in MON))] += 1
    print('   same 7 digits shuffled 300 times, best distance 0..8:', base)
