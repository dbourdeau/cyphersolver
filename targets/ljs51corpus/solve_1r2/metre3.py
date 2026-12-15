import sys, json, re, math, collections, pickle, os, hashlib
import metre as M
lex = M.lexicon()
cfg = json.load(open(sys.argv[1], encoding='utf8'))
allrx = sorted({rx for c in cfg.values() for rx in c['slots']})
R = [re.compile(r) for r in allrx]
ok = {b for b in lex if any(r.fullmatch(b) for r in R)}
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
H = ['SL.SLLLSL.SLSL', 'L.SLLLSL.SLSL']          # full, and with the first short dropped (kharm)
PATS = {"h-full": H[0][:-1] + ".", "h-kharm": H[1][:-1] + "."}
W = 4.0


def search(slots, pat, K=40, top=12, cap=500, wasl_only=('ابن',)):
    cands = []
    for rx in slots:
        r = re.compile(rx); c = []
        for b in ok:
            if r.fullmatch(b):
                for (wts, wasl, end), (n, w) in lex[b].items():
                    if w[0] in M.MARKS or 'ء' in w and len(b) < 4 and False:
                        continue
                    if b in wasl_only and not wasl:
                        continue
                    c.append((math.log(n + 1), b, w, wts, wasl, end))
        c.sort(reverse=True); cands.append(c[:cap])
    beam = {('', 'C', ''): [(0.0, [])]}
    for si, c in enumerate(cands):
        new = collections.defaultdict(list); last = si == len(cands) - 1
        for (seq, end, pb), items in beam.items():
            for sc, b, w, wts, wasl, e2 in c:
                if wasl:
                    s2 = ('L' + wts) if not seq else seq[:-1] + {'S': 'L', 'V': seq[-1], 'C': 'SL'}[end] + wts
                else:
                    s2 = seq + wts
                if len(s2) > len(pat) or not M.fits(s2[:-1], pat, False) or last and not M.fits(s2, pat, True):
                    continue
                bonus = W * math.log(1 + big.get((pb, b), 0)) if pb else 0
                for sc0, ws in items:
                    new[(s2, e2, b)].append((sc0 + sc * 0.5 + bonus, ws + [w]))
        grp = collections.defaultdict(list)
        for k, v in new.items():
            grp[k[:2]].append((max(x[0] for x in v), k))
        beam = {}
        for g, ks in grp.items():
            for _, k in sorted(ks, reverse=True)[:K]:
                beam[k] = sorted(new[k], key=lambda t: -t[0])[:2]
        if not beam:
            return 'dead at slot %d' % (si + 1)
    res = sorted((x for v in beam.values() for x in v), key=lambda t: -t[0])
    return res[:top]


for name, c in cfg.items():
    print('==', name, c['slots'])
    for pn, pat in PATS.items():
        r = search(c['slots'], pat)
        if isinstance(r, str):
            print('  [%s] %s' % (pn, r)); continue
        for sc, ws in r:
            print('  [%s] %.1f  %s' % (pn, sc, ' '.join(ws)))
