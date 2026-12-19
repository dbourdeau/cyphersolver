#!/usr/bin/env python3
"""Outils de l'extension 1931 (leticia1932), 18/12/2026. Python pur, a lancer avec python3 -I.
Usage (depuis completions/leticia1932_clave1/extension-1931/) :
  python3 -I scripts/outils_1931.py compare PIECE        # PIECE = 7r | 11r : compare passe1/passe2 -> accord
  python3 -I scripts/outils_1931.py decode PIECE         # decode la transcription d'accord avec l'alphabet de l'en-tete
  python3 -I scripts/outils_1931.py mesure PIECE         # UNE mesure (refuse de tourner deux fois)
Format des transcriptions : un jeton par groupe, separes par des blancs ; '#...' = commentaire ; [mot] = clair
copie tel quel ; '?' dans un groupe = lettre illisible ; le jeton '?' seul = groupe illisible.
En-tetes obligatoires : '# JOUR miercoles' et '# SENS D'.
Convention (decode_1931.py de leticia1932) : 'll' chiffre = une unite ; sens D (mots a l'endroit)."""
import sys, re, os, json, math, random, difflib, hashlib
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = '/Users/bdudout/Documents/cypher/_shared/cyphersolver/targets/leticia1932/key_garv114_f44.tsv'
CORP = '/Users/bdudout/Documents/cypher/dechiffrements-europe/lm-es1900/corpus-es1900-letters.txt'
SEED = 20261218
NW = 2000
VOW = set('aeiou')
FILES = {'7r': 'f7r', '11r': 'f11r'}

def load_inv(day):
    rows = [l.rstrip('\n').split('\t') for l in open(KEY, encoding='utf-8') if l.strip() and not l.startswith('#')]
    days = rows[0][1:]
    inv = {}
    for r in rows[1:]:
        c = r[1 + days.index(day)]
        assert c not in inv
        inv[c] = r[0]
    return inv

def units(s):
    out, i = [], 0
    while i < len(s):
        if s[i:i+2] == 'll': out.append('ll'); i += 2
        else: out.append(s[i]); i += 1
    return out

def read_tr(path):
    meta, toks = {}, []
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('# JOUR'): meta['jour'] = l.split()[2]
        if l.startswith('# SENS'): meta['sens'] = l.split()[2]
        if l.startswith('#') or not l.strip(): continue
        toks += l.split()
    return meta, toks

def compare(piece):
    f = FILES[piece]
    m1, t1 = read_tr(f'{BASE}/transcription_{f}_passe1.txt')
    m2, t2 = read_tr(f'{BASE}/transcription_{f}_passe2.txt')
    assert m1 == m2, (m1, m2)
    sm = difflib.SequenceMatcher(None, t1, t2, autojunk=False)
    out, rep, nag, ndis = [], [], 0, 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for t in t1[i1:i2]:
                if '?' in t and not t.startswith('['):
                    out.append('?'); rep.append(f'illisible (les deux passes) : {t}'); ndis += 1
                else:
                    out.append(t); nag += 1
        else:
            out.append('?'); ndis += 1
            rep.append(f'DESACCORD ({tag}) : passe1 = {" ".join(t1[i1:i2]) or "(rien)"}   |   passe2 = {" ".join(t2[j1:j2]) or "(rien)"}')
    hdr = f'# JOUR {m1["jour"]}\n# SENS {m1["sens"]}\n'
    open(f'{BASE}/transcription_{f}_accord.txt', 'w', encoding='utf-8').write(
        hdr + '# jetons d accord ; ? = region en desaccord ou illisible (non decodee, non devinee)\n' + ' '.join(out) + '\n')
    with open(f'{BASE}/ACCORD_{f}.md', 'w', encoding='utf-8') as g:
        g.write(f'# Comparaison des deux passes, piece {piece}\n\n')
        g.write(f'Jetons passe1 : {len(t1)} ; passe2 : {len(t2)} ; jetons en accord (identiques) : {nag} ; regions en desaccord ou illisibles : {ndis}\n\n')
        for r in rep: g.write('- ' + r + '\n')
    print(piece, 'passe1', len(t1), 'passe2', len(t2), 'accord', nag, 'desaccords/illisibles', ndis)

def classify(inv, tok):
    """-> ('clair'|'illisible'|'horscle'|'ok', decoded plain units or None)"""
    if tok.startswith('['): return 'clair', None
    if tok == '?' : return 'illisible', None
    us = units(tok)
    if any(u not in inv for u in us): return 'horscle', None
    return 'ok', [inv[u] for u in us]

def tostr(pus):
    return ''.join('n' if p == 'ñ' else p for p in pus)

def decode(piece, write=True):
    f = FILES[piece]
    meta, toks = read_tr(f'{BASE}/transcription_{f}_accord.txt')
    assert meta['sens'] == 'D'
    inv = load_inv(meta['jour'])
    lines, cov, hors, ill, clr = [], [], [], 0, 0
    for i, t in enumerate(toks):
        k, d = classify(inv, t)
        if k == 'ok': lines.append(''.join(d)); cov.append(d)
        elif k == 'horscle': lines.append('‹hors clé: ' + t + '›'); hors.append((i + 1, t))
        elif k == 'illisible': lines.append('‹?›'); ill += 1
        else: lines.append(t)
    nc = len(cov); ng = sum(1 for t in toks if not t.startswith('['))
    summary = (f'piece {piece} jour {meta["jour"]} : jetons chiffres {ng}, couverts par la cle {nc}, hors cle {len(hors)}, '
               f'illisibles/desaccords {ill}, clairs {sum(1 for t in toks if t.startswith("["))}')
    if write:
        with open(f'{BASE}/DECODAGE_{f}.txt', 'w', encoding='utf-8') as g:
            g.write('# ' + summary + '\n# groupes hors cle (position, forme) : ' + '; '.join(f'{p}:{t}' for p, t in hors) + '\n')
            g.write(' '.join(lines) + '\n')
        print(summary)
    return inv, cov

def lm_from(x):
    V = 26; N = len(x); c = [[0] * (V ** o) for o in range(5)]
    for i in range(N):
        c[1][x[i]] += 1
        if i >= 1: c[2][x[i-1]*V+x[i]] += 1
        if i >= 2: c[3][(x[i-2]*V+x[i-1])*V+x[i]] += 1
        if i >= 3: c[4][((x[i-3]*V+x[i-2])*V+x[i-1])*V+x[i]] += 1
    prev = [(c[1][w] + 1) / (N + V) for w in range(V)]
    for o in range(2, 5):
        cur = [0.0] * (V ** o)
        for ctx in range(V ** (o - 1)):
            row = c[o][ctx*V:(ctx+1)*V]; tot = sum(row); ty = sum(1 for v in row if v > 0)
            lam = tot / (tot + ty) if tot > 0 else 0.0
            low = (ctx % (V ** (o - 2))) * V if o > 2 else 0
            for w in range(V): cur[ctx*V+w] = lam * (row[w] / tot if tot > 0 else 0.0) + (1 - lam) * prev[low + w]
        prev = cur
    return [math.log(p) for p in prev]

def mesure(piece):
    f = FILES[piece]
    out = f'{BASE}/RESULTAT-MESURE_{f}.json'
    if os.path.exists(out): sys.exit('REFUS : une mesure existe deja pour cette piece (une seule mesure).')
    meta, toks = read_tr(f'{BASE}/transcription_{f}_accord.txt')
    inv = load_inv(meta['jour'])
    cip = []
    for t in toks:
        k, d = classify(inv, t)
        if k == 'ok': cip.append(units(t))
    L = lm_from([ord(c) - 97 for c in open(CORP).read() if 'a' <= c <= 'z'])
    def score(table):
        s = ''.join(tostr([table[u] for u in g]) for g in cip)
        x = [ord(c) - 97 for c in s]
        return sum(L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]] for j in range(3, len(x))) / (len(x) - 3), len(x)
    real, n = score(inv)
    cv = [c for c in inv if inv[c] in VOW]; cc = [c for c in inv if inv[c] not in VOW]
    rnd = random.Random(SEED); W = []
    for _ in range(NW):
        pv = [inv[c] for c in cv]; pc = [inv[c] for c in cc]; rnd.shuffle(pv); rnd.shuffle(pc)
        t = dict(zip(cv, pv)); t.update(zip(cc, pc)); W.append(score(t)[0])
    res = {'piece': piece, 'jour': meta['jour'], 'groupes_couverts': len(cip), 'lettres': n, 'observe': real,
           'temoins': NW, 'graine': SEED, 'temoin_max': max(W), 'temoin_moy': sum(W) / NW, 'temoin_min': min(W),
           'temoins_au_dessus_ou_egal': sum(1 for w in W if w >= real), 'seuil': max(W) + 0.30,
           'critere_observe>=max+0.30': real >= max(W) + 0.30}
    res['verdict'] = 'PASSE' if res['critere_observe>=max+0.30'] else 'ECHEC'
    json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False))

if __name__ == '__main__':
    cmd, piece = sys.argv[1], sys.argv[2]
    {'compare': compare, 'decode': decode, 'mesure': mesure}[cmd](piece)
