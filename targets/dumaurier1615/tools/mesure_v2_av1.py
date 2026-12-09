"""Mesure v2 (méthode #1441 : chiffre et glose transcrits séparément, avec positions) — Du Maurier 1615, BnF fr. 15956.
Fixé le 09/12/2026 AVANT toute validation croisée v2, avant tout gel, avant toute transcription de glose des vues 430-431.

Entrées
- chiffre : TSV `page rangee idx x_centre y_centre jeton conf` (page = vNNN ; rangee libre, p. ex. G3/D3 ou 3).
- glose   : TSV `page ligne idx x_debut x_fin y_centre mot type conf` (type = glose | clair).
- clé     : TSV `label<TAB>valeur` (lignes # ignorées ; valeur vide = nul ; label absent = non décodé).

Règles (toutes fixées ici, une fois pour toutes)
1. Jetons : on ôte «clair», les séparateurs , | : . ; / — -, les '?' isolés ; `[a/b]` -> a ; suffixe '?' ôté ; alias appliqué (ALIAS).
2. Côté de page : G si x_centre < MID (1900 px), sinon D. Rangée = (page, côté, rangee) ; y de rangée = moyenne des y des jetons.
3. Glose : seuls les mots de type `glose` ; mot raturé `x:` et mot `?` ôtés ; crochets d'abréviation gardés (contenu) ;
   minuscules, sans accents, lettres a-z seulement, j->i, v->u, y->i.
4. Rattachement d'un mot de glose à une rangée : même page, même côté (centre du mot), centre x du mot dans
   [x_min_rangée - 100, x_max_rangée + 100], et dy = y_rangée - y_mot dans [-10, 80] ; on prend le plus petit dy.
5. Jeton GLOSÉ (seuls comptés) : jeton d'une rangée qui a au moins un mot rattaché, et dont le x est dans
   [x_debut - 35, x_fin + 35] d'un mot rattaché, ou entre deux mots rattachés consécutifs séparés de 160 px au plus.
   Les jetons non glosés sont EXCLUS du décodé (donc du dénominateur) — décision prise avant le gel (conseil de Fable).
6. Ordre de lecture : pages dans l'ordre donné, côté G avant D, rangées par y croissant, jetons par x croissant ;
   glose : mots de type glose dans le même ordre (par page, côté, y, x), TOUS les mots (rattachés ou non).
7. Score S = LCS(décodé, glose) / longueur(décodé) sur la portion entière (une seule chaîne de chaque côté).
8. Témoins : 200 permutations des valeurs de la clé entre ses labels (random.Random(1615)), même couverture, même score.
   PASS si S >= 0,85 ET S >= max(témoins) + 0,30.
"""
import csv, re, sys, json, random, unicodedata, hashlib

MID = 1900
SEP = {',', '|', ':', '.', ';', '/', '—', '-', '::', ':.', ':|', '·', '·:'}
ASSIGN_DX, ASSIGN_DY = 100, (-10, 80)
COVER_M, COVER_GAP = 35, 160
NWIT, SEED = 200, 1615


def norm_tok(t, alias):
    t = t.strip()
    if not t or t.startswith('«') or t == '?' or t in SEP:
        return None
    m = re.match(r'^\[([^/\]]+)/', t)
    if m:
        t = m.group(1)
    t = t.rstrip('?')
    if not t or t in SEP:
        return None
    return alias.get(t, t)


def norm_word(w):
    w = w.strip()
    if w.startswith('x:') or w in ('?', ''):
        return ''
    w = unicodedata.normalize('NFD', w.lower().replace('ſ', 's'))
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    w = re.sub(r'[^a-z]', '', w)
    return w.replace('j', 'i').replace('v', 'u').replace('y', 'i')


def load_alias(f):
    A = {}
    if f:
        for r in csv.reader(open(f), delimiter='\t'):
            if r and not r[0].startswith('#') and len(r) >= 2:
                A[r[0]] = r[1]
    return A


def load_key(f):
    K = {}
    for r in csv.reader(open(f), delimiter='\t'):
        if not r or r[0].startswith('#'):
            continue
        K[r[0]] = r[1] if len(r) > 1 else ''
    return K


def side(x):
    return 'G' if x < MID else 'D'


def load_rows(chiffre_files, alias):
    rows = {}
    for f in chiffre_files:
        for r in csv.DictReader(open(f), delimiter='\t'):
            t = norm_tok(r['jeton'], alias)
            if t is None:
                continue
            x, y = float(r['x_centre']), float(r['y_centre'])
            k = (r['page'], side(x), str(r['rangee']))
            rows.setdefault(k, []).append((x, y, t))
    out = []
    for k, toks in rows.items():
        toks.sort()
        ys = sum(t[1] for t in toks) / len(toks)
        out.append({'page': k[0], 'side': k[1], 'id': k[2], 'y': ys, 'toks': toks,
                    'x0': toks[0][0], 'x1': toks[-1][0], 'words': []})
    return out


def load_words(glose_files):
    W = []
    for f in glose_files:
        for r in csv.DictReader(open(f), delimiter='\t'):
            if r['type'].strip() != 'glose':
                continue
            w = norm_word(r['mot'])
            if not w:
                continue
            x0, x1 = sorted((float(r['x_debut']), float(r['x_fin'])))
            W.append({'page': r['page'], 'side': side((x0 + x1) / 2), 'x0': x0, 'x1': x1,
                      'y': float(r['y_centre']), 'w': w})
    return W


def assign(rows, words):
    for w in words:
        xc = (w['x0'] + w['x1']) / 2
        best = None
        for R in rows:
            if R['page'] != w['page'] or R['side'] != w['side']:
                continue
            if not (R['x0'] - ASSIGN_DX <= xc <= R['x1'] + ASSIGN_DX):
                continue
            dy = R['y'] - w['y']
            if ASSIGN_DY[0] <= dy <= ASSIGN_DY[1] and (best is None or dy < best[0]):
                best = (dy, R)
        w['row'] = best[1] if best else None
        if best:
            best[1]['words'].append(w)


def covered(R):
    ws = sorted(R['words'], key=lambda w: w['x0'])
    iv = [(w['x0'] - COVER_M, w['x1'] + COVER_M) for w in ws]
    for a, b in zip(ws, ws[1:]):
        if b['x0'] - a['x1'] <= COVER_GAP:
            iv.append((a['x1'], b['x0']))
    return [t for t in R['toks'] if any(lo <= t[0] <= hi for lo, hi in iv)]


def order_key(pages):
    po = {p: i for i, p in enumerate(pages)}
    return lambda o: (po.get(o['page'], 99), 0 if o['side'] == 'G' else 1, o['y'])


def reading_order(words, tol=25):
    """AVENANT 2 a la regle 6 : mots deja tries (page, cote, y) ; on regroupe en lignes consecutives (meme page et meme cote, |y - moyenne de la ligne| <= tol px)
    puis on trie chaque ligne par x_debut."""
    lines, cur = [], []
    for w in words:
        if cur and (w['page'], w['side']) == (cur[-1]['page'], cur[-1]['side']) and abs(w['y'] - sum(c['y'] for c in cur) / len(cur)) <= tol:
            cur.append(w)
        else:
            if cur: lines.append(cur)
            cur = [w]
    if cur: lines.append(cur)
    return [w for l in lines for w in sorted(l, key=lambda w: w['x0'])]


def build(pages, chiffre_files, glose_files, alias):
    rows = load_rows(chiffre_files, alias)
    words = load_words(glose_files)
    assign(rows, words)
    ok = order_key(pages)
    rows.sort(key=ok)
    words.sort(key=ok)
    words = reading_order(words)  # AVENANT 2 (09/12) : ordre de lecture (lignes a +-25 px, puis x)
    toks = [t[2] for R in rows for t in covered(R)]
    gl = ''.join(w['w'] for w in words)
    return {'rows': rows, 'words': words, 'toks': toks, 'gl': gl,
            'n_tok_all': sum(len(R['toks']) for R in rows), 'n_tok_cov': len(toks),
            'n_words': len(words), 'n_words_assigned': sum(1 for w in words if w['row'])}


def lcs(a, b):
    """LCS bit-parallel (Allison-Dix / Hyyrö)."""
    if not a or not b:
        return 0
    M = {}
    for i, c in enumerate(b):
        M[c] = M.get(c, 0) | (1 << i)
    V = (1 << len(b)) - 1
    full = V
    for c in a:
        U = V & M.get(c, 0)
        V = ((V + U) | (V - U)) & full
    return len(b) - bin(V).count('1')


def score(K, toks, gl):
    d = ''.join(K.get(t, '') for t in toks)
    l = lcs(d, gl)
    return l / max(len(d), 1), l / max(len(gl), 1), len(d)


def witnesses(K, toks, gl, n=NWIT, seed=SEED):
    rnd = random.Random(seed)
    ks = sorted(K)
    vs = [K[k] for k in ks]
    out = []
    for _ in range(n):
        rnd.shuffle(vs)
        out.append(score(dict(zip(ks, vs)), toks, gl)[0])
    return out


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--key', required=True)
    ap.add_argument('--alias')
    ap.add_argument('--pages', required=True, help='ordre de lecture, ex. v430,v431')
    ap.add_argument('--chiffre', nargs='+', required=True)
    ap.add_argument('--glose', nargs='+', required=True)
    ap.add_argument('--out')
    a = ap.parse_args()
    K = load_key(a.key)
    A = load_alias(a.alias)
    B = build(a.pages.split(','), a.chiffre, a.glose, A)
    S, rec, nd = score(K, B['toks'], B['gl'])
    W = witnesses(K, B['toks'], B['gl'])
    res = {'S': round(S, 4), 'rappel': round(rec, 4), 'car_decodes': nd, 'car_glose': len(B['gl']),
           'jetons_total': B['n_tok_all'], 'jetons_gloses': B['n_tok_cov'],
           'jetons_decodes': sum(1 for t in B['toks'] if K.get(t)),
           'mots_glose': B['n_words'], 'mots_rattaches': B['n_words_assigned'],
           'temoins_n': len(W), 'temoins_max': round(max(W), 4), 'temoins_moy': round(sum(W) / len(W), 4),
           'PASS': bool(S >= 0.85 and S >= max(W) + 0.30)}
    res['decode'] = ''.join(K.get(t, '') or '·' for t in B['toks'])
    res['glose'] = B['gl']
    s = json.dumps(res, ensure_ascii=False, indent=1)
    print(s)
    if a.out:
        open(a.out, 'w').write(s + '\n')


if __name__ == '__main__':
    main()
