"""Mesure unique (PREREG.md). Score par position : pour chaque groupe syllabique de la portion tenue à l'écart,
on compare la log-probabilité (modèle de caractères 5-grammes, lettres seules, sans espaces, entraîné sur l'édition
Anker 1914 tekster.kb.dk) de la fenêtre [groupes i-3..i+3] décodée avec la vraie valeur, contre la même fenêtre où la
valeur i est remplacée par chacune de 30 valeurs syllabiques tirées au hasard (graine fixe). Score = part des
remplacements battus (égalités = 1/2), moyennée sur les positions. Témoins : 200 permutations aléatoires des valeurs
syllabiques de la clé (graines 1..200), même calcul."""
import sys, os, re, glob, math, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MINLEN = 0; SAMELEN = 0
ALPH = 'abcdefghijklmnopqrstuvwxyzæøåäöü'
def norm(s):
    s = s.lower().replace('aa', 'å')
    return ''.join(ch for ch in s if ch in ALPH)
class LM:
    def __init__(self, text, n=5):
        self.n = n; self.c = [collections.Counter() for _ in range(n + 1)]
        t = '^' * (n - 1) + text
        for i in range(n - 1, len(t)):
            for k in range(0, n):
                self.c[k + 1][t[i - k:i + 1]] += 1
        self.V = len(ALPH) + 1; self.N = len(text)
    def lp(self, s):
        t = '^' * (self.n - 1) + s; tot = 0.0
        for i in range(self.n - 1, len(t)):
            p = 1.0 / self.V
            for k in range(0, self.n):   # interpolation simple (Witten-Bell approx.)
                ctx = t[i - k:i]; g = t[i - k:i + 1]
                cc = self.c[k][ctx] if k else self.N
                if cc == 0: break
                lam = cc / (cc + 3.0)
                p = lam * self.c[k + 1][g] / cc + (1 - lam) * p
            tot += math.log(p)
        return tot
def train(globpat):
    txt = []
    for f in sorted(glob.glob(globpat)):
        raw = open(f, encoding='utf-8', errors='ignore').read()
        i = raw.find('Breve fra 1801-13 og fra 1815-17,\n')
        txt.append(norm(raw[i:] if i >= 0 else raw))
    return LM(''.join(txt), 5)
def score(items, lm, sylvals, rng_seed=12345, K=30, W=3):
    rng = random.Random(rng_seed); vals = [norm(v) if k == 'syl' else None for k, v in items]
    tot = 0.0; n = 0
    for i, (k, v) in enumerate(items):
        if k != 'syl' or not vals[i]: continue
        if MINLEN and len(vals[i]) < MINLEN: continue
        lo, hi = max(0, i - W), min(len(items), i + W + 1)
        def win(x):
            return ''.join((x if j == i else (vals[j] or '')) for j in range(lo, hi) if (j == i or items[j][0] == 'syl'))
        base = lm.lp(win(vals[i]))
        b = 0.0
        for _ in range(K):
            alt = norm(rng.choice(sylvals))
            if SAMELEN:
                while len(alt) != len(vals[i]): alt = norm(rng.choice(sylvals))
            a = lm.lp(win(alt))
            b += 1.0 if base > a else (0.5 if base == a else 0.0)
        tot += b / K; n += 1
    return tot / n if n else 0.0, n
if __name__ == '__main__':
    mod, keyp, holdp, lexglob = sys.argv[1:5]
    D = __import__(mod)
    key = D.load_key(keyp); toks = D.tokens(holdp); lm = train(lexglob)
    syl = [c for c in sorted(key) if key[c][1] == 'syl']; vals = [key[c][0] for c in syl]
    real, n = score(D.decode(toks, key), lm, vals)
    wit = []
    for seed in range(1, 201):
        v = vals[:]; random.Random(seed).shuffle(v)
        k2 = dict(key); k2.update({c: (v[i], 'syl') for i, c in enumerate(syl)})
        wit.append(score(D.decode(toks, k2), lm, vals)[0])
    best = max(wit); ok = real >= 0.85 and real >= best + 0.30
    print('positions syllabiques mesurées: %d' % n)
    print('reel=%.3f  temoins: max=%.3f moyenne=%.3f  marge=%.3f' % (real, best, sum(wit) / len(wit), real - best))
    print('VERDICT:', 'VALIDÉ' if ok else 'ÉCHEC')
