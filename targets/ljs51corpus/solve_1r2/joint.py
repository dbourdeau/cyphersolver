# verse 2: joint decode. Evidence: the red-hand classifier's letter probabilities at the open places,
# the fixed letters at places written with verse 1 signs, sign identity 6.12 = 7.1, and a word model.
import json, pickle, re, math, sys
uni, big = pickle.load(open('lm_bare.pkl', 'rb')); N = sum(uni.values())
R = json.load(open('redens_out.json', encoding='utf-8'))
AB = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
def dist(pos):
    if pos not in R: return {c: 1/28 for c in AB}
    d = dict(R[pos]); rest = max(0.02, 1 - sum(d.values())); o = [c for c in AB if c not in d]
    for c in o: d[c] = rest / len(o)
    return d
NORED = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else {'7.1', '7.2', 'F', '5.12', '6.1'}
D = {p: ({c: 1/28 for c in AB} if p in NORED else dist(p)) for p in ['4.12','5.1','5.4','5.5','5.7','5.12','6.1','6.8','6.12','7.2','7.6','F']}
LAM = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
def words(rx, minf=2): return [w for w in uni if uni[w] >= minf and re.fullmatch(rx, w)]
def lw(w): return LAM * math.log(uni[w] / N)
def lp(p, c): return math.log(D[p][c])
A = '[%s]' % AB
S1 = [(lp('4.12', w[0]) + lw(w), w) for w in words(A + 'تي')]
S2 = [(lp('5.1', w[0]) + lp('5.4', w[3]) + lw(w), w) for w in words(A + 'ري' + A)]
S3 = [(lp('5.5', w[0]) + lp('5.7', w[2]) + lw(w), w) for w in words(A + 'ا' + A)]
S4 = [(lp('5.12', w[4]) + lp('6.1', w[5]) + lw(w), w) for w in words('بالم' + A + A + 'ه', 1)]
S6 = [(lp('6.8', w[2]) + lp('6.12', w[6]) + lw(w), w) for w in words('ال' + A + 'رار' + A, 1)]
S7 = [(lp('F', w[0]) + lp('7.2', w[2]) + lw(w), w) for w in words(A + A + A, 5)]
S9 = [(lp('7.6', w[0]) + lw(w), w) for w in words(A + 'اير')]
for n, s in (('W1', S1), ('W2', S2), ('W3', S3), ('W4', S4), ('W6', S6), ('W9', S9)):
    s.sort(reverse=True); print(n, '  '.join('%s %.1f' % (w, x) for x, w in s[:10]))
def bg(a, b): return 1.5 * math.log(1 + big.get((a, b), 0))
T = []
for x6, w6 in S6[:60]:
    for x7, w7 in S7:
        if w7[1] != w6[6]: continue
        T.append((x6 + x7 + bg(w6, w7) + bg(w7, 'ابن') + bg('تلي', w6), w6, w7))
T.sort(reverse=True)
print('W6+W7 (same sign at 6.12 and 7.1):')
for x, a, b in T[:25]: print('  %.1f  %s %s  [%d before ابن]' % (x, a, b, big.get((b, 'ابن'), 0)))
H = []
for x1, w1 in S1[:25]:
    for x2, w2 in S2[:40]:
        for x3, w3 in S3[:30]:
            for x4, w4 in S4[:6]:
                H.append((x1 + x2 + x3 + x4 + bg(w1, w2) + bg(w2, w3) + bg(w3, w4), ' '.join((w1, w2, w3, w4))))
H.sort(reverse=True)
print('first half:')
for x, s in H[:15]: print('  %.1f  %s' % (x, s))
