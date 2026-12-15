# Lombard (Vercors -> FF Section, 23/6/1944) : outils communs (reprise 29/11/2026).
# Transcriptions = celles gelees le 25/11 (ww2-lombard-vercors), recopiees dans ../transcription (SHA256SUMS verifie).
import os, re, random
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASK_SEED = 19440623      # graine du tirage des positions tenues a part (fixee dans PREREG.md)
MASK_N = 32               # 10 % du clair (319 lettres)

def _read(name):
    t = open(os.path.join(BASE, 'transcription', name)).read()
    return ''.join(l for l in t.splitlines() if not l.startswith('#'))

def body():
    s = re.sub('[^A-Z]', '', _read('chiffre-canonique.txt'))
    assert s.startswith('WMDAQSGBEZ') and s.endswith('WMDAQ')
    b = s[10:-5]; assert len(b) == 320
    return b

def variant(v):
    b = body()
    if v == 'V320': return b
    if v == 'VGAP': return b[:50] + '?????' + b[50:]      # groupe raye (apres XDNBT) = 5 lettres perdues
    if v == 'VSGB': return 'SGBEZ' + b                    # SGBEZ dans le texte transpose
    raise ValueError(v)

def plain():
    p = re.sub('[^A-Z]', '', _read('clair-canonique.txt')); assert len(p) == 319
    return p

def holdout():
    return sorted(random.Random(MASK_SEED).sample(range(319), MASK_N))

def train_plain():
    """clair avec '.' aux positions tenues a part (jamais lues pendant la recherche)"""
    p = list(plain())
    for i in holdout(): p[i] = '.'
    return ''.join(p)

def order(key):
    if isinstance(key, str):
        return sorted(range(len(key)), key=lambda i: (key[i], i))
    return list(key)

def enc(text, key):
    o = order(key); k = len(o)
    return ''.join(text[c::k] for c in o)

def dec(text, key):
    o = order(key); k = len(o); n = len(text)
    full, extra = divmod(n, k)
    lens = [full + (1 if c < extra else 0) for c in range(k)]
    cols = [None] * k; p = 0
    for c in o:
        cols[c] = text[p:p + lens[c]]; p += lens[c]
    out = []
    for r in range(full + 1):
        for c in range(k):
            if r < len(cols[c]): out.append(cols[c][r])
    return ''.join(out)

def align_pairs(d, p):
    """alignement de Levenshtein (sub=1, indel=1) ; renvoie {position du clair: lettre dechiffree alignee}"""
    n, m = len(d), len(p)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        Di, Dp, di = D[i], D[i - 1], d[i - 1]
        for j in range(1, m + 1):
            Di[j] = min(Dp[j - 1] + (di != p[j - 1]), Dp[j] + 1, Di[j - 1] + 1)
    i, j, out = n, m, {}
    while i > 0 and j > 0:
        if D[i][j] == D[i - 1][j - 1] + (d[i - 1] != p[j - 1]):
            out[j - 1] = d[i - 1]; i -= 1; j -= 1
        elif D[i][j] == D[i - 1][j] + 1: i -= 1
        else: j -= 1
    return out

def agree_at(d, positions, validation=False):
    """accord (aligne) entre le dechiffrement d et le clair, compte sur les seules positions donnees.
    Hors validation, l'alignement se fait contre train_plain() : les lettres tenues a part ne sont jamais lues."""
    p = plain() if validation else train_plain(); al = align_pairs(d, p)
    return sum(1 for i in positions if al.get(i) == p[i]) / len(positions)

def train_positions():
    h = set(holdout()); return [i for i in range(319) if i not in h]
