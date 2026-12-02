# verse 2: which wordings use most of the letters verse 1 lacks (th j h kh d sh s. t. z. + lam-alif)?
import pickle, re, math, itertools
uni, big = pickle.load(open('lm_bare.pkl', 'rb'))
NEW = 'جحخشصظ'            # th, d, t. are placed (7.6, 5.7, 5.12); lam-alif handled as 'لا'
def cands(rx, minf=2): return [w for w in uni if uni[w] >= minf and re.fullmatch(rx, w)]
ANY = '[%sلبفمكنيسذعه]' % NEW
W1 = cands(ANY + '[تم][ين]')
W2 = cands('(لا|' + ANY + ')ر[ين]' + ANY) + ['لا ' + w for w in cands('ر[ين]' + ANY)]
W3 = cands('[%sع]اد' % NEW)
W4 = cands('بالمط(لا|[%sي])ه' % NEW, 1)
W5 = cands('ت(لا|[%sل])ي' % NEW)
W6 = cands('ال[%sبنيسذد]رار[يه%s]' % (NEW, NEW))
print(len(W1), len(W2), len(W3), len(W4), len(W5), len(W6)); print('W4', W4, 'W5', W5, 'W6', W6, 'W3', W3)
res = []
def newl(ws):
    s = ''.join(ws); return set(c for c in s if c in NEW) | ({'L'} if 'لا' in s.replace('لا ', 'لا') and any('لا' in w[:2] or 'لا' in w for w in ws[1:2]) else set())
for a in W1:
    for b in W2:
        for c in W3:
            for e in W5:
                for f in W6:
                    ws = [a, b, c, 'بالمطيه', e, f]
                    # each new letter must sit on one sign position: forbid the same new letter in two different slots
                    slots = [a[0], b[:2] if b.startswith('لا') else b[0], b[-1], c[0], e[1:-1], f[2], f[-1]]
                    nl = [x for x in slots if x in NEW or x == 'لا']
                    if len(nl) != len(set(nl)): continue
                    old = [x for x in slots if not (x in NEW or x == 'لا')]
                    sc = sum(math.log(uni.get(w.replace('لا ', ''), 1)) for w in ws)
                    res.append((len(nl), sc, ' '.join(ws)))
res.sort(reverse=True)
print(len(res))
seen = 0
for n, sc, s in res[:40]: print(n, '%.1f' % sc, s)
