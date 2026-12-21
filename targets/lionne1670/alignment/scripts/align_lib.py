"""Bibliothèque d'alignement nombres -> segments de clair (1J1300). python3 -I, stdlib seule.
Lit UNIQUEMENT alignement/frozen/. Les lignes sont chargées à la demande : load_lines(ids)."""
import os, re, math, random, unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FROZEN = os.path.join(ROOT, "frozen")
JOKER = None
MAXL = 4


def norm_clair(txt, line_no=None):
    """Normalisation (écrite dans PREREG 1J865) : '&' -> 'et' ; accents supprimés ; minuscules ;
    v->u ; j->i ; tout sauf a-z et '?' supprimé (espaces, apostrophes, ponctuation, chiffres)."""
    t = txt.replace("&", " et ")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.lower().replace("v", "u").replace("j", "i")
    t = "".join(c for c in t if ("a" <= c <= "z") or c == "?")
    return t


def parse_tokens(body, with_tilde=False):
    """Un jeton = un nombre. 'N~' : suffixe ignoré (nombre = N), compté. Jeton entre crochets
    contenant '{' (ex. [2{4|6}]) = nombre incertain = joker. Autre jeton entre crochets
    (commençant par '[/' ou '[[') = remarque, pas un nombre : ignoré."""
    out = []
    for tok in body.strip().split(":"):
        tok = tok.strip()
        if not tok:
            continue
        if tok.startswith("["):
            if "{" in tok and not tok.startswith("[/") and not tok.startswith("[["):
                out.append((JOKER, False))
            continue
        tilde = tok.endswith("~")
        core = tok.rstrip("~")
        assert core.isdigit(), tok
        out.append((int(core), tilde))
    return out if with_tilde else [x for x, _ in out]


def load_lines(ids=None):
    cons = {}
    for l in open(os.path.join(FROZEN, "consensus-strict.txt"), encoding="utf-8"):
        m = re.match(r"L(\d+) : (.*)$", l.strip())
        if m:
            cons[int(m.group(1))] = parse_tokens(m.group(2))
    clair = {}
    for l in open(os.path.join(FROZEN, "CLAIR-INTERLIGNE.txt"), encoding="utf-8"):
        m = re.match(r"L(\d+) : (.*)$", l.strip())
        if m and not l.startswith("#") and int(m.group(1)) <= 14:
            clair[int(m.group(1))] = norm_clair(m.group(2))
    ids = sorted(ids if ids is not None else [i for i in clair])
    return {i: (cons[i], clair[i]) for i in ids}


# ---------------------------------------------------------------- modèle
class Model:
    def __init__(self, lines, alpha=0.5, beta=2.0):
        self.lines = lines          # {id: (tokens, clair)}
        self.alpha, self.beta = alpha, beta
        letters = Counter("".join(c for _, c in lines.values()))
        tot = sum(letters.values())
        self.u = {k: v / tot for k, v in letters.items()}
        self.cnt = defaultdict(Counter)   # nombre -> Counter(seg)
        self.f = Counter()                # fréquence des segments
        self.lenc = Counter()             # fréquence des longueurs
        self.assign = {}                  # id -> [segs]

    def _lam(self, l):
        return (self.lenc[l] + 1.0) / (sum(self.lenc.values()) + MAXL)

    def _q(self, s):
        p = self._lam(len(s))
        for ch in s:
            p *= self.u.get(ch, 1e-3)
        return p

    def _B(self, s):
        F = sum(self.f.values())
        return (self.f[s] + self.beta * self._q(s)) / (F + self.beta)

    def _add(self, lid, sign):
        toks, _ = self.lines[lid]
        for t, s in zip(toks, self.assign[lid]):
            self.lenc[len(s)] += sign
            if "?" in s:
                continue
            self.f[s] += sign
            if t is not JOKER:
                self.cnt[t][s] += sign

    def viterbi(self, lid):
        toks, clair = self.lines[lid]
        N, T = len(toks), len(clair)
        NEG = -1e18
        dp = [[NEG] * (T + 1) for _ in range(N + 1)]
        bp = [[0] * (T + 1) for _ in range(N + 1)]
        dp[0][0] = 0.0
        Fsum = sum(self.f.values())
        for i in range(N):
            t = toks[i]
            Ct = sum(self.cnt[t].values()) if t is not JOKER else 0
            for p in range(T + 1):
                if dp[i][p] <= NEG / 2:
                    continue
                for l in range(1, MAXL + 1):
                    if p + l > T:
                        break
                    s = clair[p:p + l]
                    B = self._B(s)
                    if t is JOKER or "?" in s:
                        sc = math.log(B)
                    else:
                        sc = math.log((self.cnt[t][s] + self.alpha * B) / (Ct + self.alpha))
                    v = dp[i][p] + sc
                    if v > dp[i + 1][p + l]:
                        dp[i + 1][p + l] = v
                        bp[i + 1][p + l] = l
        if dp[N][T] <= NEG / 2:
            return None, NEG
        segs, p = [], T
        for i in range(N, 0, -1):
            l = bp[i][p]
            segs.append(clair[p - l:p])
            p -= l
        return segs[::-1], dp[N][T]

    def init_random(self, rng):
        for lid, (toks, clair) in self.lines.items():
            N, T = len(toks), len(clair)
            while True:
                ls = [rng.randint(1, MAXL) for _ in range(N)]
                # corriger pour sommer à T
                for _ in range(2000):
                    d = T - sum(ls)
                    if d == 0:
                        break
                    j = rng.randrange(N)
                    if d > 0 and ls[j] < MAXL:
                        ls[j] += 1
                    elif d < 0 and ls[j] > 1:
                        ls[j] -= 1
                if sum(ls) == T:
                    break
            segs, p = [], 0
            for l in ls:
                segs.append(clair[p:p + l]); p += l
            self.assign[lid] = segs
            self._add(lid, +1)

    def fit(self, seed, sweeps=25):
        rng = random.Random(seed)
        self.init_random(rng)
        total = 0.0
        for sw in range(sweeps):
            order = list(self.lines)
            rng.shuffle(order)
            changed, total = 0, 0.0
            for lid in order:
                self._add(lid, -1)
                segs, sc = self.viterbi(lid)
                if segs is None:
                    segs = self.assign[lid]; sc = 0.0
                if segs != self.assign[lid]:
                    changed += 1
                self.assign[lid] = segs
                self._add(lid, +1)
                total += sc
            if changed == 0:
                break
        return total

    def lexicon(self, min_support=1):
        lex = {}
        for n, c in self.cnt.items():
            items = [(s, k) for s, k in c.items() if k > 0]
            if not items:
                continue
            items.sort(key=lambda x: (-x[1], len(x[0]), x[0]))
            sup = sum(k for _, k in items)
            if sup >= min_support:
                lex[n] = (items[0][0], items[0][1], sup,
                          items[1][0] if len(items) > 1 else "")
        return lex


def best_fit(lines, alpha, beta, seeds, sweeps=25, min_support=1):
    """Plusieurs graines ; retient celle de meilleure log-vraisemblance d'APPRENTISSAGE."""
    best = None
    for sd in seeds:
        m = Model(lines, alpha, beta)
        sc = m.fit(sd, sweeps)
        if best is None or sc > best[0]:
            best = (sc, sd, m)
    return best


# ---------------------------------------------------------------- mesure
def place_score(pred, clair):
    """pred : liste (segment prédit ou None). Placement monotone : un token non couvert prend
    1..4 lettres ; un token couvert prend 1..4 lettres ; crédit = len(seg) si longueur égale ET
    correspondance exacte ('?' du clair = joker). Retourne lettres créditées max (la ligne doit
    être couverte exactement)."""
    N, T = len(pred), len(clair)
    NEG = -1
    dp = [[NEG] * (T + 1) for _ in range(N + 1)]
    dp[0][0] = 0
    for i in range(N):
        s = pred[i]
        for p in range(T + 1):
            if dp[i][p] < 0:
                continue
            for l in range(1, MAXL + 1):
                if p + l > T:
                    break
                cr = 0
                if s is not None and len(s) == l:
                    if all(a == b or b == "?" for a, b in zip(s, clair[p:p + l])):
                        cr = l
                if dp[i][p] + cr > dp[i + 1][p + l]:
                    dp[i + 1][p + l] = dp[i][p] + cr
    return dp[N][T]


def evaluate(lex, test_lines, perm=None):
    """lex : {nombre: segment} ; perm : dict de remplacement (témoin). Retourne
    (lettres justes, lettres prédites, segments justes (approx.), nb segments prédits, nb non-jokers, nb couverts)."""
    good = pred_l = ncov = nnj = 0
    for lid, (toks, clair) in test_lines.items():
        pred = []
        for t in toks:
            if t is not JOKER:
                nnj += 1
            if t is not JOKER and t in lex:
                s = (perm or lex)[t]
                pred.append(s); pred_l += len(s); ncov += 1
            else:
                pred.append(None)
        good += place_score(pred, clair)
    return good, pred_l, ncov, nnj


def permuted_lexicon(lex, seed):
    keys = sorted(lex)
    vals = [lex[k] for k in keys]
    rng = random.Random(seed)
    rng.shuffle(vals)
    return dict(zip(keys, vals))
