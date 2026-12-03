import sys, json, re, math, collections, pickle, os
import metre as M
lex = M.lexicon()
cfg = json.load(open(sys.argv[1], encoding='utf8'))
allrx = sorted({rx for c in cfg.values() for rx in c['slots']})
R = [re.compile(r) for r in allrx]
ok = {b for b in lex if any(r.fullmatch(b) for r in R)}
BG = 'bg_' + str(abs(hash(tuple(allrx))) % 10**8) + '.pkl'
import hashlib
BG = 'bg_' + hashlib.md5('|'.join(allrx).encode()).hexdigest()[:8] + '.pkl'
if os.path.exists(BG):
    big = pickle.load(open(BG, 'rb'))
else:
    big = collections.Counter()
    for l in open(M.CORPUS, encoding='utf8'):
        w = [M.bare(x) for x in l.split()]
        for a, b in zip(w, w[1:]):
            if a in ok and b in ok:
                big[(a, b)] += 1
    pickle.dump(big, open(BG, 'wb'))
print('bigrams', len(big))
W = 4.0


def search(slots, pat, tie=None, K=60, top=20, cap=500):
    cands = []
    for rx in slots:
        r = re.compile(rx); c = []
        for b in ok:
            if r.fullmatch(b):
                for (wts, wasl, end), (n, w) in lex[b].items():
                    c.append((math.log(n + 1), b, w, wts, wasl, end))
        c.sort(reverse=True); cands.append(c[:cap])
    beam = {('', 'C', None, ''): [(0.0, [])]}
    for si, c in enumerate(cands):
        new = collections.defaultdict(list); last = si == len(cands) - 1
        for (seq, end, tv, pb), items in beam.items():
            for sc, b, w, wts, wasl, e2 in c:
                if wasl:
                    s2 = ('L' + wts) if not seq else seq[:-1] + {'S': 'L', 'V': seq[-1], 'C': 'SL'}[end] + wts
                else:
                    s2 = seq + wts
                if len(s2) > len(pat) or not M.fits(s2[:-1], pat, False) or last and not M.fits(s2, pat, True):
                    continue
                tv2 = tv
                if tie and si == tie[0]: tv2 = b[tie[1]]
                if tie and si == tie[2] and b[tie[3]] != tv: continue
                bonus = W * math.log(1 + big.get((pb, b), 0)) if pb else 0
                for sc0, ws in items:
                    new[(s2, e2, tv2, b)].append((sc0 + sc * 0.5 + bonus, ws + [w]))
        # prune: keep best K per (seq,end,tv), over last words
        grp = collections.defaultdict(list)
        for k, v in new.items():
            grp[k[:3]].append((max(x[0] for x in v), k))
        beam = {}
        for g, ks in grp.items():
            for _, k in sorted(ks, reverse=True)[:K]:
                beam[k] = sorted(new[k], key=lambda t: -t[0])[:3]
        if not beam:
            print('  dead at slot', si + 1); return
    res = sorted((x for v in beam.values() for x in v), key=lambda t: -t[0])
    for sc, ws in res[:top]:
        print('  %.1f  %s' % (sc, ' '.join(ws)))


for name, c in cfg.items():
    for pn, pat in (('strict', M.TAWIL), ('loose', M.TAWIL2)):
        print('==', name, pn, c['slots'])
        search(c['slots'], pat, tie=c.get('tie'))
