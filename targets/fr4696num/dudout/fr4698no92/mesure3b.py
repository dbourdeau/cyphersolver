"""Protocole 3 (PREREG3-no92.md) : no 92, ff. 177-178, six cles Nevers.
python3 -I -B mesure3b.py puissance DOSSIER CORPUS SORTIE.json   (ne decode rien des ff. 177-178 : si copies-92/ existe, n'en prend que les longueurs de suites et le desaccord entre copies)
python3 -I -B mesure3b.py mesure    DOSSIER CORPUS SORTIE.json   (une seule fois)
Temoins : seules les valeurs d'UNE lettre sont melangees entre leurs nombres ; che, per, qu, noms et nulles restent en place."""
import sys, re, os, difflib, json, math, random, glob, unicodedata
from collections import Counter
MODE, W, C, OUT = sys.argv[1:5]
assert not os.path.exists(OUT)
AL = 'abcdefghilmnopqrstuz'
NOMS = ['n19', 'n35', 'n20', 'n37', 'n25', 'n46']      # liste figee
SEUIL, NT = 0.05 / 6, 2000                             # Bonferroni pour six cles
LONG = [22, 30, 24, 7, 12, 7, 4, 8, 6, 10, 4]          # approchees, copies a 800 px ; remplacees par les vraies des que copies-92/ existe


def norm(t):
    t = unicodedata.normalize('NFD', t.lower()).replace('v', 'u').replace('j', 'i')
    return ''.join(c for c in t if c in AL)


def livre(f):
    t = open(f, encoding='utf-8', errors='replace').read()
    a, b = t.find('*** START'), t.find('*** END')
    return norm(t[a + 80:b if b > 0 else None])


fs = sorted(glob.glob(C + '/pg*.txt'))
RES = livre(fs[-1])                       # livre reserve aux textes artificiels
txt = ''.join(livre(f) for f in fs[:-1])
c1, c2 = Counter(txt), Counter(txt[i:i + 2] for i in range(len(txt) - 1))
c3 = Counter(txt[i:i + 3] for i in range(len(txt) - 2))
N = len(txt)
P1 = {a: c1[a] / N for a in AL}
P2 = {a + b: (c2[a + b] + 20 * P1[b]) / (c1[a] + 20) for a in AL for b in AL}
P3 = {a + b + c: (c3[a + b + c] + 20 * P2[b + c]) / (c2[a + b] + 20) for a in AL for b in AL for c in AL}
U = math.log(1 / 20)
S1 = {k: math.log(v) - U for k, v in P1.items()}
S2 = {k: math.log(v) - U for k, v in P2.items()}
S3 = {k: math.log(v) - U for k, v in P3.items()}


def cle(f):
    K, nul, code = {}, set(), []
    for l in open(f, encoding='utf-8'):
        n, v = l.rstrip('\n').split('\t')[:2]
        if v == 'nulle':
            nul.add(int(n))
        elif re.fullmatch(r'[a-zA-Z]{1,4}', v) and v.islower():
            v = norm(v.replace('y', 'i'))
            if v: K[int(n)] = v
        else:
            code.append(int(n))
    return K, nul, code or sorted(nul)


CLES = {k: cle(f'{W}/cles-92b/{k}.tsv') for k in NOMS}


def segs(run, ph, K, nul):
    cur, res = [], []
    for i in range(ph, len(run) - 1, 2):
        g = run[i:i + 2]
        n = int(g) if g.isdigit() else -1
        if n in nul:
            continue
        if n in K:
            cur.append(n)
        elif cur:
            res.append(cur); cur = []
    if cur:
        res.append(cur)
    return res


def vrais(sg, K):
    s = 0.
    for g in sg:
        w = ''.join(K[x] for x in g)
        for i in range(len(w)):
            s += S1[w[i]] if i == 0 else S2[w[i-1:i+1]] if i == 1 else S3[w[i-2:i+1]]
    return s


def score(pre, K):
    """somme du gain sur le hasard ; pour chaque suite, la meilleure des deux phases"""
    return sum(max(vrais(a, K), vrais(b, K)) for a, b in pre)


def test(runs, nom, nt, seed):
    K, nul, _ = CLES[nom]
    pre = [(segs(r, 0, K, nul), segs(r, 1, K, nul)) for r in runs]
    s = score(pre, K); nums = sorted(x for x in K if len(K[x]) == 1); vals = [K[x] for x in nums]
    rng = random.Random(seed); T = []
    for _ in range(nt):
        v = vals[:]; rng.shuffle(v)
        T.append(score(pre, {**K, **dict(zip(nums, v))}))
    m = sum(T) / nt; sd = (sum((x - m) ** 2 for x in T) / nt) ** .5 or 1.
    return s, (1 + sum(x >= s - 1e-9 for x in T)) / (nt + 1), (s - m) / sd


def runs_de(f):
    """une suite = tous les chiffres entre deux passages en clair ; espaces et points ignores ;
    [n] = nombre surligne ou signe special : coupure ; suites de moins de 4 chiffres (nombres isoles) ecartees du score"""
    out = []
    for l in open(f, encoding='utf-8'):
        if '|' not in l or '-int' in l.split('|')[0]:
            continue
        for bloc in re.split(r'\([^)]*\)', l.split('|', 1)[1]):
            for m in re.split(r'\[[^\]]*\]|[A-Za-z]', bloc):
                d = re.sub(r'[^0-9?]', '', m)
                if len(d) >= 4:
                    out.append(d)
    return out


def abime(s, t, rng):
    s = list(s)
    for j in range(len(s)):
        if rng.random() < t:
            s[j] = '?' if rng.random() < .3 else str(rng.randrange(10))
    return ''.join(s)


def artificiel(nom, rng):
    """italien du livre reserve, chiffre avec la cle ; 15 % de nombres de code"""
    K, nul, codes = CLES[nom]
    H, M = {}, []
    for n, v in K.items():
        if len(v) == 1: H.setdefault(v, []).append(n)
        else: M.append((len(v), v, n))
    if nom == 'n35': H.setdefault('c', [36])           # usage connu : 36 sert pour e et pour c
    out = []
    for l in LONG:
        i = rng.randrange(len(RES) - 500); d = ''
        while len(d) < l:
            m = [x for x in M if RES.startswith(x[1], i)]
            if rng.random() < .15: d += f'{rng.choice(codes):02d}'
            elif m and rng.random() < .5: x = max(m); d += f'{x[2]:02d}'; i += x[0]
            else:
                if RES[i] in H: d += f'{rng.choice(H[RES[i]]):02d}'
                i += 1
        out.append(d[:l])
    return out


def reel(rng, src):
    """extraits du f. 120v (apprentissage), pris a une limite de groupe"""
    out = []
    for l in LONG:
        r = rng.choice([r for r in src if len(r) >= l]); i = 2 * rng.randrange((len(r) - l) // 2 + 1)
        out.append(r[i:i + l])
    return out


R = {'seuil': SEUIL}
if MODE == 'puissance':
    src = runs_de(W + '/copies-120v/copie-A.txt')
    TAUX = [0.0, 0.02, 0.05]
    if os.path.exists(W + '/copies-92/copie-B.txt'):
        ra, rb = (runs_de(f'{W}/copies-92/copie-{c}.txt') for c in 'AB')
        ja, jb = ''.join(ra), ''.join(rb)
        eg = sum(m.size for m in difflib.SequenceMatcher(None, ja, jb, False).get_matching_blocks())
        TAUX, LONG = [1 - eg / max(len(ja), len(jb))], [len(r) for r in ra]
    mx = max(map(len, src)) // 2 * 2
    LONG = [x for l in LONG for x in [mx] * (l // mx) + [l % mx] if x]
    R['longueurs'], R['taux'] = LONG, TAUX
    print('longueurs', LONG, 'total', sum(LONG))
    for taux in TAUX:
        for nom_src in ['f120v (n19)'] + NOMS + ['hasard']:
            rng = random.Random(20261223); ok = Counter(); T = 1000 if nom_src == 'hasard' else 200
            for k in range(T):
                ex = (reel(rng, src) if nom_src[0] == 'f' else artificiel(nom_src, rng) if nom_src in NOMS else
                      [''.join(str(rng.randrange(10)) for _ in range(l)) for l in LONG])
                cps = [[abime(e, taux, rng) for e in ex] for _ in 'AB']      # deux copies, erreurs independantes
                for nom in NOMS:
                    ok[nom] += all(test(c, nom, 400, k)[1] <= SEUIL for c in cps)
            R[f'{nom_src} / {taux:.3f}'] = {n: ok[n] / T for n in NOMS}
            print(f'{nom_src:12s} erreurs {taux:.3f}', R[f'{nom_src} / {taux:.3f}'], flush=True)
else:
    for nom in NOMS:
        for cop in 'AB':
            ru = runs_de(f'{W}/copies-92/copie-{cop}.txt')
            s, p, z = test(ru, nom, NT, 20261224)
            R[f'{nom} {cop}'] = {'score': s, 'p': p, 'z': z, 'chiffres': sum(map(len, ru))}
            print(nom, cop, R[f'{nom} {cop}'])
    ok = [n for n in NOMS if all(R[f'{n} {c}']['p'] <= SEUIL for c in 'AB')]
    R['decision'] = ok[0] if len(ok) == 1 else 'indecis : ' + ', '.join(ok) if ok else 'aucune cle montree'
    print(R['decision'])
json.dump(R, open(OUT, 'x'), ensure_ascii=False, indent=1)
