"""Mesure unique (PREREG.md) : couverture lexicale des lettres décodées de la portion tenue à l'écart,
clé réelle contre 200 témoins (permutations des valeurs syllabiques 247-359, graines 1..200)."""
import sys, re, glob, random, collections
sys.path.insert(0, __import__('os').path.dirname(__file__))
from decode import load_key, tokens, decode
def lexicon(globpat):
    c = collections.Counter()
    for f in sorted(glob.glob(globpat)):
        c.update(re.findall(r'[a-zæøåäöüé]+', open(f, encoding='utf-8', errors='ignore').read().lower()))
    return {w for w, n in c.items() if len(w) >= 3 and n >= 2}
def segments(items):
    segs, cur = [], ''
    for k, v in items:
        if k == 'syl': cur += v.lower()
        else:
            if cur: segs.append(cur)
            cur = ''
    if cur: segs.append(cur)
    return segs
def coverage(segs, lex, maxw=20):
    tot = cov = 0
    for s in segs:
        n = len(s); best = [0] * (n + 1)
        for i in range(1, n + 1):
            b = best[i - 1]
            for L in range(3, min(maxw, i) + 1):
                if s[i - L:i] in lex: b = max(b, best[i - L] + L)
            best[i] = b
        tot += n; cov += best[n]
    return cov / tot if tot else 0.0, tot
if __name__ == '__main__':
    keyp, holdp, lexglob = sys.argv[1:4]
    key = load_key(keyp); lex = lexicon(lexglob); toks = tokens(holdp)
    real, n = coverage(segments(decode(toks, key)), lex)
    syl = [c for c in sorted(key) if key[c][1] == 'syl']; vals = [key[c][0] for c in syl]
    wit = []
    for seed in range(1, 201):
        v = vals[:]; random.Random(seed).shuffle(v)
        k2 = dict(key); k2.update({c: (v[i], 'syl') for i, c in enumerate(syl)})
        wit.append(coverage(segments(decode(toks, k2)), lex)[0])
    best = max(wit); ok = real >= 0.85 and real >= best + 0.30
    print('lexique: %d formes ; lettres mesurées: %d' % (len(lex), n))
    print('reel=%.3f  temoins: max=%.3f moyenne=%.3f  marge=%.3f' % (real, best, sum(wit) / len(wit), real - best))
    print('VERDICT:', 'VALIDÉ' if ok else 'ÉCHEC')
