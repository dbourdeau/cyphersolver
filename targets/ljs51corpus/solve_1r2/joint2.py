"""Joint pass, 2 Dec 2026: every candidate letter per sign as now called, every lexicon word that fits each word slot,
and the tawil test of metre5 over the whole line. Run from the main checkout (needs lex.pkl)."""
import sys, io, contextlib, pickle, itertools, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import metre5 as M
L = pickle.load(open('lex.pkl', 'rb'))
AL = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
def words(pat, mincount=2):
    out = {}
    for combo in itertools.product(*pat):
        w = ''.join(combo); v = L.get(w)
        if v:
            n = sum(x[0] for x in v.values())
            if n >= mincount: out[w] = (n, set(v))
    return out
def run(name, slots, show=True):
    W = [words(p) for p in slots]
    if any(not w for w in W): print(name, ': a slot has no word', [len(w) for w in W]); return
    S = [set().union(*[s for _, s in w.values()]) for w in W]
    r = M.test(S)
    print('%-58s words per slot %s -> %s' % (name, [len(w) for w in W], ('SCANS, %d scansions' % len(r)) if r else 'no scan'))
    if r and show:
        seen = collections.Counter()
        for p, s, hist in r:
            line = []
            for i, sc in enumerate(hist):
                c = sorted(((n, w) for w, (n, ss) in W[i].items() if any(k[0] == sc for k in ss)), reverse=True)[:4]
                line.append('/'.join(w for n, w in c))
            seen[' | '.join(line)] += 1
        for l, n in seen.most_common(12): print('    ', l)
    return r
A = [AL]
w1 = [AL, 'ت', 'ي']; w1n = ['مكفسح', 'ت', 'ي']
w2 = ['ش', 'ر', 'ي', 'فب']
w3 = ['حجعخ', 'ا', 'ده']; w3n = ['حج', 'ا', 'د']
w4 = ['ب', 'ا', 'ل', 'م', 'طهظ']; w5 = [AL, 'ه']; w45 = ['ب', 'ا', 'ل', 'م', 'طهظ', AL, 'ه']
w6 = ['ت', 'ل', 'ي']
w7 = ['ا', 'ل', AL, 'ر', 'ا', 'ر', 'ي']; w7n = ['ا', 'ل', 'بسد', 'ر', 'ا', 'ر', 'ي']
w8 = [AL, 'ي', AL]; w8r = [AL, 'ي', 'ر']; w8s = ['ي', AL]
w9 = ['ا', 'ب', 'ن']; w10 = ['ث', 'ا', 'ي', 'ر']
print('A. letters as called (narrow sets)')
run('A1 divider kept (بالمط | يه)', [w1n, w2, w3n, w4, ['ي', 'ه'], w6, w7n, w8, w9, w10])
run('A2 divider ignored (بالمطيه one word)', [w1n, w2, w3n, ['ب', 'ا', 'ل', 'م', 'ط', 'ي', 'ه'], w6, w7n, w8, w9, w10])
print('B. every open sign free')
run('B1 divider kept', [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10])
run('B2 divider ignored', [w1, w2, w3, w45, w6, w7, w8, w9, w10])
run('B3 divider ignored, word 8 = ي + one sign (faint mark no sign)', [w1, w2, w3, w45, w6, w7, w8s, w9, w10])
run('B4 divider kept, word 8 ends in ر', [w1, w2, w3, w4, w5, w6, w7, w8r, w9, w10])
run('B5 divider ignored, word 8 ends in ر', [w1, w2, w3, w45, w6, w7, w8r, w9, w10])
print('C. one whole word given up at a time (any word of that length), divider ignored')
base = [w1, w2, w3, w45, w6, w7, w8, w9, w10]
for i in range(9):
    s = base[:]; s[i] = [AL] * len(base[i])
    if len(base[i]) <= 4: run('C word %d free (%d letters)' % (i + 1, len(base[i])), s, show=True)

print('D. two whole words given up at a time, divider ignored')
for i, j in itertools.combinations([0, 1, 2, 4, 6], 2):
    s = base[:]; s[i] = [AL] * len(base[i]); s[j] = [AL] * len(base[j]); run('D words %d and %d free' % (i + 1, j + 1), s, show=False)
print('E. one sign missed: a letter added anywhere in one word (any letter), divider ignored')
for i in [0, 1, 2, 4, 6]:
    for pos in range(len(base[i]) + 1):
        s = base[:]; s[i] = base[i][:pos] + [AL] + base[i][pos:]; r = run('E word %d, a letter added at place %d' % (i + 1, pos + 1), s)
for pos in range(8):
    s = base[:]; s[5] = w7[:pos] + [AL] + w7[pos:]; run('E word 6 (ال.راري), a letter added at place %d' % (pos + 1), s)
print('F. a short word missed between two words (one or two letters), divider ignored')
for i in range(1, 9):
    for n in (1, 2):
        s = base[:i] + [[AL] * n] + base[i:]; run('F %d-letter word before word %d' % (n, i + 1), s, show=(n == 2))

print('G. divider kept, 5.12 free (بالم + any letter), then with other words free too')
w4a = ['ب', 'ا', 'ل', 'م', AL]
g = [w1, w2, w3, w4a, w5, w6, w7, w8, w9, w10]
run('G1 divider kept, 5.12 any letter', g)
for i in [0, 2, 4, 5, 7]:
    s = g[:]; s[i] = [AL] * len(g[i]); run('G2 and word %d free' % (i + 1), s)
s = g[:]; s[3] = [AL] * 5; run('G3 word 4 any five letters', s)
s = g[:]; s[3] = ['ب'] + [AL] * 4; run('G4 word 4 = ب + any four letters', s)
