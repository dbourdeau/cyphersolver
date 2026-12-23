# Bibliothèque mesure-E (copie de mesure-D/lib.py, écarts marqués « ÉCART E »). python3 -I -B. Ne lit que les chemins qu'on lui passe.
# Modèle : chaque nombre n porte une valeur v = chaîne de 0..L lettres (0 = nul, 1 = lettre,
# 2-4 = syllabe/digramme, long = mot du nomenclateur). Apprentissage EM (avant-arrière) sur
# l'alignement monotone et contigu d'un groupe de nombres sur les lettres de sa glose.
import re, random, unicodedata, difflib, math
from collections import defaultdict, Counter

LINE = re.compile(r'^P(\d+)\.g(\d+)\s+\[([^\]]*)\]\s+(\S+)(.*)$')
NUMLINE = re.compile(r'^P(\d+)\.g(\d+)\s+(\S+)')

def split_top(s):
    out = []; cur = ''; d = 0
    for c in s:
        if c == '{': d += 1
        if c == '}': d -= 1
        if c == '.' and d == 0: out.append(cur); cur = ''
        else: cur += c
    if cur: out.append(cur)
    return [t for t in out if t]

def clean_tok(t):
    return t if re.fullmatch(r'\d+', t) else None

def parse(path, with_gloss=True):
    """-> liste de groupes dict(page,g,raw,toks,nums) ; nums: int ou None (nombre douteux)."""
    groups = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if with_gloss:
            m = LINE.match(line)
            if not m: continue
            p, g, gl, seq, _ = m.groups()
        else:
            m = NUMLINE.match(line)
            if not m: continue
            p, g, seq = m.groups(); gl = None
        if seq.endswith(')'): seq = seq[:-1]
        # ÉCART E (1) : le lecteur A de lecture-E écrit « ( » devant le premier nombre d'un arc : marque d'arc, retirée.
        toks = [t[1:] if t.startswith('(') else t for t in split_top(seq)]
        groups.append(dict(page=p, g=int(g), raw=gl, toks=toks,
                           nums=[int(t) if clean_tok(t) else None for t in toks]))
    return groups

def gloss_info(raw):
    """-> (glose normalisée ou None, statut) ; statut in sure|douteuse|sans|exclue."""
    if raw is None: return None, 'sans'
    r = raw.strip()
    if r in ('—', '-', '–', ''): return None, 'sans'
    low = r.casefold()
    # ÉCART E (2) : « barré(e) », « raturé(e) », « illisible » (champ glose) = pas de glose, comme « biffé ».
    if ('biff' in low or '…' in r or '...' in r or 'tache' in low or '"' in r or '«' in r
            or re.search(r'barr[ée]|\brature|\bratur[ée]|illisib', low)):
        return None, 'exclue'
    dout = any(ch in r for ch in '?{}|()')
    r = re.sub(r'\{([^|}]*)\|[^}]*\}', r'\1', r)
    r = r.casefold().replace('ß', 'ss')
    r = ''.join(c for c in unicodedata.normalize('NFD', r) if not unicodedata.combining(c))
    r = r.replace('w', 'v')
    r = re.sub(r'[^a-z]', '', r)
    if not r: return None, 'exclue'
    return r, ('douteuse' if dout else 'sure')

def is_big(n): return n is not None and n >= 1000

# ---------------- EM ----------------
LCAP = 40
class Model:
    def __init__(self, alpha=1.0, learn_q=False, init_aligned=True):
        # v2 (choix documenté dans LOG.md) : prior de longueur FIXE (q0 nul = 0,05) et initialisation
        # par les groupes lettre à lettre (k = nb de lettres) et les groupes d'un seul nombre.
        self.alpha = alpha; self.learn_q = learn_q; self.init_aligned = init_aligned
        self.c = defaultdict(Counter)   # comptes attendus c[n][v]
        self.f = None; self.q = None

    def init_prior(self, items):
        lc = Counter()
        for it in items: lc.update(it['gloss'])
        tot = sum(lc.values())
        self.f = {ch: (lc[ch] + 0.5) / (tot + 13) for ch in 'abcdefghijklmnopqrstuvwxyz'}
        qs = [0.05, 0.70, 0.15, 0.05] + [0.05 * (0.7 ** k) for k in range(LCAP - 3)]
        qb = [0.02] + [0.98 / LCAP] * LCAP
        self.q = {'s': self._normq(qs), 'b': self._normq(qb)}

    @staticmethod
    def _normq(q):
        q = list(q[:LCAP + 1]) + [1e-9] * max(0, LCAP + 1 - len(q)); s = sum(q)
        return [x / s for x in q]

    def p0(self, v, cls):
        L = len(v)
        if L > LCAP: return 1e-300
        p = self.q[cls][L]
        for ch in v: p *= self.f.get(ch, 1e-4)
        return p

    def pv(self, n, v):
        cls = 'b' if is_big(n) else 's'
        base = self.p0(v, cls)
        if n is None: return base
        cn = self.c.get(n)
        if not cn: return base
        return (cn.get(v, 0.0) + self.alpha * base) / (sum(cn.values()) + self.alpha)

    def estep(self, items):
        newc = defaultdict(Counter); qc = {'s': Counter(), 'b': Counter()}; ll = 0.0
        for it in items:
            nums, g, w = it['nums'], it['gloss'], it['w']
            k, L = len(nums), len(g)
            P = [[[0.0] * (L + 1) for _ in range(L + 1)] for _ in range(k)]
            for i, n in enumerate(nums):
                for a in range(L + 1):
                    for b in range(a, L + 1):
                        P[i][a][b] = self.pv(n, g[a:b])
            F = [[0.0] * (L + 1) for _ in range(k + 1)]; F[0][0] = 1.0
            for i in range(k):
                for a in range(L + 1):
                    if F[i][a] == 0.0: continue
                    for b in range(a, L + 1):
                        F[i + 1][b] += F[i][a] * P[i][a][b]
            Z = F[k][L]
            if Z <= 0: continue
            ll += w * math.log(Z)
            B = [[0.0] * (L + 1) for _ in range(k + 1)]; B[k][L] = 1.0
            for i in range(k - 1, -1, -1):
                for a in range(L + 1):
                    s = 0.0
                    for b in range(a, L + 1): s += P[i][a][b] * B[i + 1][b]
                    B[i][a] = s
            for i, n in enumerate(nums):
                cls = 'b' if is_big(n) else 's'
                for a in range(L + 1):
                    if F[i][a] == 0.0: continue
                    for b in range(a, L + 1):
                        post = F[i][a] * P[i][a][b] * B[i + 1][b] / Z
                        if post < 1e-6: continue
                        qc[cls][b - a] += w * post
                        if n is not None: newc[n][g[a:b]] += w * post
        return newc, qc, ll

    def fit(self, items, iters=30, log=None):
        self.init_prior(items)
        if self.init_aligned:
            for it in items:
                k, g = len(it['nums']), it['gloss']
                if k == 1 and it['nums'][0] is not None: self.c[it['nums'][0]][g] += it['w']
                elif k == len(g):
                    for n, ch in zip(it['nums'], g):
                        if n is not None: self.c[n][ch] += it['w']
        for t in range(iters):
            newc, qc, ll = self.estep(items)
            self.c = newc
            for cls in (('s', 'b') if self.learn_q else ()):
                tot = sum(qc[cls].values())
                if tot > 0:
                    self.q[cls] = self._normq([(qc[cls][L] + 0.1) / (tot + 0.1 * (LCAP + 1)) for L in range(LCAP + 1)])
            if log is not None: log.append(f'iter {t+1} loglik {ll:.3f}')
        return self

    def table(self, min_top=1.0, min_share=0.5):
        """-> {n: (v, top, share, total)} pour les nombres 'connus'."""
        out = {}
        for n, cn in self.c.items():
            tot = sum(cn.values())
            if tot <= 0: continue
            v, top = max(cn.items(), key=lambda kv: (kv[1], -len(kv[0])))
            share = top / tot
            if top >= min_top and share >= min_share:
                out[n] = (v, round(top, 3), round(share, 3), round(tot, 3))
        return out

def build_items(groups, reader):
    items = []; st = Counter()
    for gr in groups:
        g, s = gloss_info(gr['raw']); st[s] += 1
        if g is None or not gr['nums']: continue
        items.append(dict(nums=gr['nums'], gloss=g, w=(1.0 if s == 'sure' else 0.5),
                          statut=s, page=gr['page'], gid=gr['g'], reader=reader))
    return items, st

# ---------------- portion : suite de nombres présente à l'identique chez l'autre lecteur -------------
def confirmed_groups(gx, gy):
    """gx, gy : groupes d'une même page (lecteur X, autre lecteur Y). Renvoie les groupes de X dont tous
    les nombres sont nets et figurent à l'identique, contigus, dans le flux de Y (alignement difflib)."""
    a = [t for gr in gx for t in gr['toks']]; b = [t for gr in gy for t in gr['toks']]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); amap = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): amap[i1 + k] = j1 + k
    out = []; pos = 0
    for gr in gx:
        idx = list(range(pos, pos + len(gr['toks']))); pos += len(gr['toks'])
        if not idx or any(x is None for x in gr['nums']): continue
        if not all(i in amap for i in idx): continue
        js = [amap[i] for i in idx]
        if any(js[t + 1] != js[t] + 1 for t in range(len(js) - 1)): continue
        out.append(gr)
    return out

# ---------------- notation tolérante aux groupes mixtes ----------------
INF = -10 ** 9
def _best(nums, g, tab, bounded):
    k, L = len(nums), len(g)
    best = [[INF] * (L + 1) for _ in range(k + 1)]; best[0][0] = 0
    for i, n in enumerate(nums):
        e = tab.get(n); v = e[0] if e else None
        lim = L if (not bounded or is_big(n) or (v is not None and len(v) > 4)) else 4
        for a in range(L + 1):
            if best[i][a] == INF: continue
            for b in range(a, min(L, a + lim) + 1):
                gain = 1 if (v and g[a:b] == v) else 0
                if best[i][a] + gain > best[i + 1][b]: best[i + 1][b] = best[i][a] + gain
            if v and g[a:a + len(v)] == v and len(v) > lim:
                b = a + len(v)
                if best[i][a] + 1 > best[i + 1][b]: best[i + 1][b] = best[i][a] + 1
    return best[k][L]

def score_group(nums, g, tab):
    """tab : {n: (v,...)} ; v == '' = nul prédit (non noté). Renvoie dict."""
    known = sum(1 for n in nums if n in tab and tab[n][0] != '')
    nulls = sum(1 for n in nums if n in tab and tab[n][0] == '')
    r = _best(nums, g, tab, True)
    if r == INF: r = _best(nums, g, tab, False)
    k = len(nums)
    typ = 'mot' if k == 1 else ('lettre-a-lettre' if k == len(g) else 'mixte')
    # notation stricte (référence, comme mesure-gloses-P112) : position i <-> lettre i si k == len(g)
    strict = 0
    if k == len(g):
        strict = sum(1 for i, n in enumerate(nums) if n in tab and tab[n][0] == g[i])
    elif k == 1 and nums[0] in tab:
        strict = int(tab[nums[0]][0] == g)
    return dict(n=k, known=known, correct=max(r, 0), nulls=nulls, type=typ, strict=strict)

def score_set(test, tab):
    tot = dict(n=0, known=0, correct=0, nulls=0, strict=0); by = defaultdict(lambda: Counter())
    for t in test:
        s = score_group(t['nums'], t['gloss'], tab)
        for key in tot: tot[key] += s[key]
        for key in ('known', 'correct', 'n'): by[s['type']][key] += s[key]; by['statut:' + t['statut']][key] += s[key]
        by[s['type']]['groupes'] += 1; by['statut:' + t['statut']]['groupes'] += 1
    return tot, by

def scored_tab(tab):
    return {n: e for n, e in tab.items() if e[0] != ''}

def perm_tab(tab, rng):
    keys = sorted(n for n, e in tab.items() if e[0] != ''); vals = [tab[k][0] for k in keys]; rng.shuffle(vals)
    out = {k: (v,) for k, v in zip(keys, vals)}
    for n, e in tab.items():
        if e[0] == '': out[n] = ('',)
    return out

def freq_tab(tab, letter):
    return {n: ((letter,) if e[0] != '' else ('',)) for n, e in tab.items()}

def acc(c, k): return (c / k) if k else float('nan')
