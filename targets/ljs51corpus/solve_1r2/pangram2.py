# verse 2 under the pangram hypothesis: signs new in verse 2 carry the letters verse 1 lacks
import pickle, itertools, math, sys
uni, big = pickle.load(open('lm_bare.pkl', 'rb'))
N = ['ج', 'ح', 'خ', 'ش', 'ص', 'ط', 'ظ', 'L']          # L = lam-alif
V = ['S20', 'S21', 'S22', 'S23', 'S25', 'S26', 'S27', 'S28', 'S29']
YV = {'S26', 'S29'}                                    # may also be a variant of the ya sign
T13 = sys.argv[1] if len(sys.argv) > 1 else 'ت'        # letter of 4.13
words = [['S20', T13, 'ي'], ['S21', 'ر', 'ي', 'S22'], ['S23', 'ا', 'د'], ['ب', 'ا', 'ل', 'م', 'S25', 'S26', 'ه'],
         ['ت', 'S27', 'ي'], ['ا', 'ل', 'S28', 'ر', 'ا', 'ر', 'S29'], ['S29', '?'], ['ا', 'ب', 'ن'], ['ث', 'ا', 'ي', 'ر']]
MINF = int(sys.argv[2]) if len(sys.argv) > 2 else 2
def ok(w): return uni.get(w, 0) >= MINF
def render(w, a):
    return ''.join(('لا' if a.get(x) == 'L' else a.get(x, x)) for x in w)
res = []
EXTRA = {'S20': 'كمف', 'S22': 'بفم', 'S23': 'ع', 'S27': 'ل', 'S28': 'بنيسذ', 'S26': 'ين', 'S29': 'يه', 'S21': 'ك', 'S25': 'ن'}
opts = {v: N + list(EXTRA.get(v, '')) for v in V}
def rec(i, a, used):
    if i == len(V):
        sc = 0; out = []
        for k, w in enumerate(words):
            s = render(w, a)
            if k == 1 and a.get('S21') == 'L':
                r = s[2:]
                if not ok(r): return
                sc += math.log(uni[r]); out.append('لا ' + r); continue
            if k == 6:
                c = [x for x in uni if len(x) == 2 and x[0] == s[0] and uni[x] >= 50]
                if not c: return
                b = max(c, key=lambda x: uni[x]); out.append(b + '*'); continue
            if not ok(s): return
            sc += math.log(uni[s]); out.append(s)
        res.append((len(used), sc, ' '.join(out))); return
    v = V[i]
    for L in opts[v]:
        if L in N and L in used: continue
        a[v] = L
        # early pruning on completed words
        bad = False
        for k, w in enumerate(words):
            if k in (1, 6): continue
            if all((x in a) or (not x.startswith('S')) for x in w) and v in w:
                if not ok(render(w, a)): bad = True; break
        if not bad:
            rec(i + 1, a, used | ({L} if L in N else set()))
        del a[v]
rec(0, {}, set())
res.sort(reverse=True)
print(len(res), 'consistent assignments')
for n, sc, s in res[:25]: print(n, '%.1f' % sc, s)
