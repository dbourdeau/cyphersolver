"""Mesure d'étalonnage, pièce I (Meyerfeldt -> Charles XII, 1er juillet 1713).

Usage : python3 -I -B mesure_I.py KEY.tsv CLAIR.txt CHIFFRE1.txt [CHIFFRE2.txt ...]
Règles : voir PREREG-I.md (ce script en est l'exécution ; il est haché avec lui).
Ecrit le résultat sur la sortie standard (JSON + texte) ; n'écrit aucun fichier.
"""
import json
import random
import re
import sys
import unicodedata

JOKER = '\u00b7'          # '·' : jamais présent dans le clair normalisé -> toujours une erreur
SEED_TABLES = 1713070101
SEED_SHUFFLE = 1713070102
N_WITNESS = 200


# ---------- clé ----------
def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8').read().splitlines():
        if not line or line.startswith('# ') or line.startswith('code\t'):
            continue
        code, value = line.split('\t')[:2]
        key[code] = value
    out = {}
    for code, value in key.items():
        if code in ('XX', '##', 'HP'):
            continue                      # jokers
        if code == 'HO':
            out[code] = 'w'               # règle : HO -> w (variante v rapportée à part)
        elif code == 'XB':
            out[code] = 'ei'              # règle : XB -> ei
        else:
            if not re.fullmatch(r'[a-z]+', value):
                raise SystemExit(f'valeur inattendue pour {code}: {value!r}')
            out[code] = value
    # contrôles imposés par le protocole
    assert out['DM'] == 'm' and out['DK'] == 'k' and out['LH'] == 'l', out
    return out


# ---------- chiffré -> suite de codes ----------
TOKEN = re.compile(r'\{[^}]*\}|\S+')


def read_codes(path):
    """Renvoie (codes, variantes) ; codes = liste de codes (str) ou JOKER, dans l'ordre de lecture."""
    codes, variants = [], []
    for line in open(path, encoding='utf-8').read().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        label, body = line.split(':', 1)
        for tok in TOKEN.findall(body):
            if tok.startswith('{'):
                a, b = tok[1:-1].split('|', 1)
                variants.append((path.rsplit('/', 1)[-1], label.strip(), a.strip(), b.strip()))
                parts = a.split()
            else:
                parts = [tok]
            for p in parts:
                c = p.replace('?', '')
                if c == '=' or re.fullmatch(r'\(\d+\)', c) or c == '':
                    continue
                if c in ('XX', '##', 'HP', '-'):
                    codes.append(JOKER)
                else:
                    codes.append(c)
    return codes, variants


def decode(codes, table):
    out = []
    for c in codes:
        if c == JOKER:
            out.append(JOKER)
        elif c in table:
            out.append(table[c])
        else:
            out.append(JOKER)             # code inconnu : joker (signalé dans le rapport)
    return ''.join(out)


# ---------- clair ----------
def normalise_plain(path):
    lines = []
    for line in open(path, encoding='utf-8').read().splitlines():
        if line.startswith('%'):          # en-tête, adresse, formules, remarques : exclus
            continue
        lines.append(line)
    s = '\n'.join(lines)
    s = re.sub(r'\[[^\]]*\]', '', s)      # notes du transcripteur entre crochets
    s = s.lower()
    for a, b in (('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('ß', 'ss'), ('ſ', 's'), ('j', 'i'), ('y', 'i')):
        s = s.replace(a, b)
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('j', 'i').replace('y', 'i')
    return re.sub(r'[^a-z]', '', s)


# ---------- Levenshtein semi-global (extrémités du clair libres) ----------
def semiglobal_myers(p, t):
    """min sur les sous-chaînes u de t de lev(p, u) ; algorithme bit-parallèle de Myers/Hyyrö."""
    m = len(p)
    mask = (1 << m) - 1
    high = 1 << (m - 1)
    peq = {}
    for i, ch in enumerate(p):
        peq[ch] = peq.get(ch, 0) | (1 << i)
    pv, mv, score = mask, 0, m
    best = m
    for ch in t:
        eq = peq.get(ch, 0)
        xv = eq | mv
        xh = ((((eq & pv) + pv) & mask) ^ pv) | eq
        ph = (mv | ~(xh | pv)) & mask
        mh = pv & xh
        if ph & high:
            score += 1
        elif mh & high:
            score -= 1
        ph = (ph << 1) & mask
        mh = (mh << 1) & mask
        pv = (mh | ~(xv | ph)) & mask
        mv = ph & xv
        if score < best:
            best = score
    return best


def semiglobal_dp(p, t):
    """Même distance, par programmation dynamique, avec chemin (pour le diagnostic)."""
    n, m = len(p), len(t)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = i
        pi = p[i - 1]
        prev, cur = D[i - 1], D[i]
        for j in range(1, m + 1):
            cur[j] = min(prev[j - 1] + (pi != t[j - 1]), prev[j] + 1, cur[j - 1] + 1)
    jbest = min(range(m + 1), key=lambda j: D[n][j])
    # chemin : liste de (i_p ou None, j_t ou None)
    path, i, j = [], n, jbest
    while i > 0:
        if j > 0 and D[i][j] == D[i - 1][j - 1] + (p[i - 1] != t[j - 1]):
            path.append((i - 1, j - 1)); i -= 1; j -= 1
        elif D[i][j] == D[i - 1][j] + 1:
            path.append((i - 1, None)); i -= 1
        else:
            path.append((None, j - 1)); j -= 1
    path.reverse()
    return D[n][jbest], j, jbest, path


def sim(dec, plain):
    return 1 - semiglobal_myers(dec, plain) / len(dec)


def main(argv):
    keyp, plainp, cps = argv[0], argv[1], argv[2:]
    table = load_key(keyp)
    codes, variants = [], []
    for cp in cps:
        c, v = read_codes(cp)
        codes += c; variants += v
    plain = normalise_plain(plainp)
    dec = decode(codes, table)
    unknown = sorted({c for c in codes if c != JOKER and c not in table})
    res = {'n_signes': len(codes), 'n_jokers': dec.count(JOKER), 'len_decode': len(dec),
           'len_clair': len(plain), 'codes_inconnus': unknown}
    d = semiglobal_myers(dec, plain)
    res['distance'] = d
    res['similarite'] = round(1 - d / len(dec), 4)
    # variante HO = v (descriptif)
    tv = dict(table); tv['HO'] = 'v'
    decv = decode(codes, tv)
    res['similarite_HO_v'] = round(sim(decv, plain), 4)
    # témoins 1 : tables permutées
    rng = random.Random(SEED_TABLES)
    keys = sorted(table)
    vals = [table[k] for k in keys]
    wt = []
    for _ in range(N_WITNESS):
        v = vals[:]; rng.shuffle(v)
        wt.append(sim(decode(codes, dict(zip(keys, v))), plain))
    # témoins 2 : chaîne mélangée
    rng2 = random.Random(SEED_SHUFFLE)
    ws = []
    for _ in range(N_WITNESS):
        l = list(dec); rng2.shuffle(l)
        ws.append(sim(''.join(l), plain))

    def stats(w):
        s = sorted(w)
        return {'max': round(s[-1], 4), 'q99': round(s[197], 4), 'median': round(s[99], 4),
                'rang': 1 + sum(1 for x in w if x >= res['similarite']), 'sur': len(w) + 1}
    res['temoins_tables'] = stats(wt)
    res['temoins_melange'] = stats(ws)
    res['meilleur_temoin'] = round(max(max(wt), max(ws)), 4)
    # diagnostic : alignement et confusion code -> lettre attendue
    d2, j0, j1, path = semiglobal_dp(dec, plain)
    assert d2 == d, (d2, d)
    # position de chaque caractère du déchiffré -> code d'origine
    owner = []
    for c in codes:
        v = JOKER if c == JOKER else table.get(c, JOKER)
        owner += [c if c != JOKER else 'JOKER'] * len(v)
    conf = {}
    for ip, jt in path:
        if ip is None:
            continue
        c = owner[ip]
        exp = plain[jt] if jt is not None else '∅'
        conf.setdefault(c, {}).setdefault(exp, 0)
        conf[c][exp] += 1
    res['alignement_clair'] = [j0, j1]
    res['confusion'] = conf
    res['insertions_clair'] = sum(1 for ip, jt in path if ip is None)
    # trace lisible : déchiffré / clair alignés
    top = ''.join(dec[ip] if ip is not None else '-' for ip, jt in path)
    bot = ''.join(plain[jt] if jt is not None else '-' for ip, jt in path)
    res['variantes'] = variants
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print('\n# DECHIFFRE\n' + dec)
    print('\n# CLAIR NORMALISE\n' + plain)
    print('\n# ALIGNEMENT (haut = déchiffré, bas = clair)')
    for k in range(0, len(top), 100):
        print(top[k:k + 100]); print(bot[k:k + 100]); print()


if __name__ == '__main__':
    main(sys.argv[1:])
