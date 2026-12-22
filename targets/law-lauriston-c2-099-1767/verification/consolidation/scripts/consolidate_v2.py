"""Consolidation « Inde 1766 » : fusionne K_AB (F5A 45, keys/K_F5A_AB.tsv) et K_A (EM sur C2 99 portion A, keys/KA_key.tsv),
avec la 3e opinion KJ (EM joint F5A-B + C2 99 A) et un test de concordance au niveau de la ligne.
VERSION v2 : le corpus C2 99 = portion A + vue 088 arbitrée (inputs/C2099_H088_arbitre.txt, vue GRILLÉE, matériel d'apprentissage déclaré). Mêmes règles et mêmes seuils que v1.
usage: python3 -I consolidate.py CONSOLIDATION_DIR  (écrit INDE1766-consolidee.tsv, conflits.tsv, stats.json dans CONSOLIDATION_DIR/out/)
Règles de niveau (fixées avant calcul, voir CONSOLIDATION.md §Méthode)."""
import sys, os, re, json, unicodedata, collections
SPILL = 14
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')  # default: verification/consolidation, relative to this script
keys = os.path.join(root, '..', 'keys')
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('œ', 'oe').replace('æ', 'ae')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return re.sub(r'[^a-z]', '', s)
def loadkey(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('group'): continue
        f = l.rstrip('\n').split('\t')
        k[f[0]] = dict(v=f[1], n=int(f[2]), share=float(f[3]), alt=f[4] if len(f) > 4 else '')
    return k
def loadcorp(paths):
    """retourne text, tokens [(code, win0, win1, view)]"""
    text = ''; toks = []; view = ''
    pend = []
    for p in paths:
        for l in open(p, encoding='utf-8'):
            if l.startswith('#'):
                m = re.match(r'# (v\d+)', l)
                if m: view = m.group(1)
                continue
            if '|' not in l: continue
            a, b = l.split('|', 1)
            s0 = len(text)
            for w in re.split(r"[\s'’\-]+", a):
                w = norm(w)
                if w: text += w
            s1 = len(text)
            for t in re.findall(r'"[^"]*"|\d+', b):
                if t.startswith('"'): continue
                toks.append((t, s0, s1, view))
    return text, toks
def win(text, t): return text[max(0, t[1] - SPILL): t[2] + SPILL]
def stats(corp, code, v):
    """occ, concordantes, base (part des jetons de tout le corpus dont la fenêtre contient v)"""
    text, toks = corp
    occ = [t for t in toks if t[0] == code]
    conc = sum(1 for t in occ if v and v in win(text, t))
    base = sum(1 for t in toks if v and v in win(text, t)) / max(1, len(toks))
    return len(occ), conc, base
I = os.path.join(root, 'inputs')
C2 = loadcorp([os.path.join(I, 'C2099_A_train.txt'), os.path.join(I, 'C2099_H088_arbitre.txt')])
FB = loadcorp([os.path.join(I, 'F5A_B1_train.txt'), os.path.join(I, 'F5A_B2.txt')])
FA = loadcorp([os.path.join(I, 'F5A_A_train.txt')])
KF = loadkey(os.path.join(keys, 'K_F5A_AB.tsv'))
KC = loadkey(os.path.join(keys, 'KA_key.tsv'))
KJ = loadkey(os.path.join(root, 'em_runs', 'KJ_key.tsv'))
KB = loadkey(os.path.join(root, 'em_runs', 'KB_key.tsv'))
codes = sorted(set(KF) | set(KC) | set(KJ) | set(KB) | {t[0] for t in C2[1]} | {t[0] for t in FB[1]}, key=int)
v086 = {t[0] for t in C2[1] if t[3] == 'v086'}
ctx = {}
for l in open(os.path.join(I, 'C2099_A_train.txt'), encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    a_, b_ = l.split('|', 1)
    for t in b_.split():
        ctx.setdefault(t, []).append(a_.strip())
c2codes = {t[0] for t in C2[1]}
def rel(a, b):
    if not a or not b: return 'na'
    if a == b: return 'egal'
    if a in b or b in a: return 'compatible'
    return 'conflit'
def ok(o, c, b, minocc, minrate=0.75, minlift=0.30):
    return o >= minocc and c / o >= minrate and c / o - b >= minlift
K5A = loadkey(os.path.join(I, 'F5A_kA_key.tsv'))
from math import comb
def ptail(t):
    """P(X >= c), X ~ Bin(o, max(base, 0.02)) : chance qu'une valeur quelconque de même fréquence se trouve dans autant de fenêtres"""
    o, c, b = t
    if o == 0: return 1.0
    b = max(b, 0.02)
    return sum(comb(o, k) * b ** k * (1 - b) ** (o - k) for k in range(c, o + 1))
def pool(t1, t2):
    o = t1[0] + t2[0]; c = t1[1] + t2[1]
    b = (t1[2] * t1[0] + t2[2] * t2[0]) / o if o else 0
    return (o, c, b)
Z = (0, 0, 0.0)
PS, PP = 0.002, 0.02       # seuils : sûr / probable (voir CONSOLIDATION.md)
rows = []; confl = []
for g in codes:
    f = KF.get(g); c = KC.get(g); j = KJ.get(g); kb = KB.get(g); k5 = K5A.get(g)
    vf = norm(f['v']) if f else ''; vc = norm(c['v']) if c else ''
    raw = 'f5a_seul' if f and not c else 'c2_seul' if c and not f else rel(vf, vc) if f and c else 'aucun'
    nA = sum(1 for t in C2[1] if t[0] == g)
    T = lambda corp, v: stats(corp, g, v) if v else Z
    pF = ptail(T(C2, vf)) if vf and nA else 1.0                      # valeur F5A testée sur C2 99 A : INDÉPENDANT (K_AB n'a pas vu C2 99)
    pC = ptail(pool(T(FB, vc), T(FA, vc))) if vc and f else 1.0       # valeur C2 99 testée sur F5A : INDÉPENDANT (K_A n'a pas vu F5A)
    if raw == 'egal': v, rel2 = vf, 'accord-egal'
    elif raw == 'compatible':
        lo, hi = sorted((vf, vc), key=len)
        th = T(C2, hi)
        v = hi if th[0] and th[1] == th[0] else lo   # la valeur la plus longue si elle figure dans la fenêtre de TOUTES les occurrences C2 99 A, sinon la sous-chaîne commune
        rel2 = 'accord-compatible'
    elif raw == 'conflit':
        a_, b_ = pF <= PP, pC <= PP
        if a_ and not b_: v, rel2 = vf, 'F5A-confirme-par-C2'
        elif b_ and not a_: v, rel2 = vc, 'C2-confirme-par-F5A'
        elif a_ and b_: v, rel2 = '', 'CONFLIT-reel'
        else: v, rel2 = '', 'desaccord-non-teste'
    elif raw == 'f5a_seul': v, rel2 = vf, 'F5A-seul'
    elif raw == 'c2_seul': v, rel2 = vc, 'C2-seul'
    else: v, rel2 = '', 'aucun'
    tC = T(C2, v); tB = T(FB, v); tA = T(FA, v)
    # F5A seul : test croisé entre pièces F5A (A seule -> B ; B seule -> A), indépendant car chaque clé n'a pas vu l'autre pièce
    px = 1.0
    if rel2 == 'F5A-seul' and v:
        ps = []
        if k5 and norm(k5['v']) == v and tB[0]: ps.append(ptail(tB))
        if kb and norm(kb['v']) == v and tA[0]: ps.append(ptail(tA))
        px = min(ps) if ps else 1.0
    p1 = ptail(tC) if v and nA else 1.0
    if rel2 in ('CONFLIT-reel',): lvl = 'conflit'
    elif rel2 == 'desaccord-non-teste': lvl = 'non-tranche'
    elif not v: lvl = 'sans-valeur'
    elif len(v) < 2: lvl = 'douteux'
    elif rel2 in ('accord-egal', 'accord-compatible', 'F5A-confirme-par-C2') and p1 <= PS: lvl = 'sûr'
    elif rel2 in ('accord-egal', 'accord-compatible', 'F5A-confirme-par-C2') and p1 <= PP: lvl = 'probable'
    elif rel2 == 'C2-confirme-par-F5A' and ptail(pool(tB, tA)) <= PP: lvl = 'probable'
    elif rel2 == 'F5A-seul' and px <= PP: lvl = 'probable'
    else: lvl = 'douteux'
    vraw = (f['v'] if v == vf else c['v']) if v and (f or c) else ''
    if v and f and c and v not in (vf, vc): vraw = v
    fcontre = 'oui' if (vf and nA >= 3 and T(C2, vf)[1] == 0) else 'non'
    ccontre = 'oui' if (vc and f and pool(T(FB, vc), T(FA, vc))[0] >= 3 and pool(T(FB, vc), T(FA, vc))[1] == 0) else 'non'
    row = dict(code=g, valeur=vraw, valeur_norm=v, niveau=lvl, relation=rel2, relation_brute=raw,
               F5A_Kab=f['v'] if f else '', F5A_n=f['n'] if f else '', F5A_share=f['share'] if f else '',
               C2A_Ka=c['v'] if c else '', C2A_n=c['n'] if c else '', C2A_share=c['share'] if c else '',
               joint_KJ=j['v'] if j else '', F5A_B_seul=kb['v'] if kb else '', F5A_A_seul=k5['v'] if k5 else '',
               occ_C2A=nA, conc_C2A=tC[1] if v else '', base_C2A=f'{tC[2]:.2f}' if v else '', p_C2A=f'{p1:.4f}' if v and nA else '',
               occ_F5A_B=tB[0] if v else len([t for t in FB[1] if t[0] == g]), conc_F5A_B=tB[1] if v else '', base_F5A_B=f'{tB[2]:.2f}' if v else '',
               occ_F5A_A=tA[0] if v else len([t for t in FA[1] if t[0] == g]), conc_F5A_A=tA[1] if v else '',
               p_croise_F5A=f'{px:.4f}' if rel2 == 'F5A-seul' else '',
               accord_interne_F5A='oui' if (k5 and kb and v and norm(k5['v']) == norm(kb['v']) == v) else 'non',
               dans_C2A='oui' if g in c2codes else 'non', vu_v086='oui' if g in v086 else 'non',
               F5A_absent_de_C2A_3occ=fcontre, C2A_absent_de_F5A_3occ=ccontre, glose_C2A=' // '.join(ctx.get(g, [])[:2]))
    rows.append(row)
    if raw == 'conflit':
        cc_ = T(C2, vc); fb = T(FB, vf)
        confl.append(dict(code=g, classe=rel2, F5A_absent_de_C2A_3occ=fcontre, C2A_absent_de_F5A_3occ=ccontre, F5A_Kab=f['v'], F5A_n=f['n'], F5A_share=f['share'], C2A_Ka=c['v'], C2A_n=c['n'], C2A_share=c['share'],
                          joint_KJ=j['v'] if j else '', F5A_B_seul=kb['v'] if kb else '', F5A_A_seul=k5['v'] if k5 else '', occ_C2A=nA,
                          valF5A_sur_C2A=f"{T(C2, vf)[1]}/{nA} p={pF:.4f}", valC2A_sur_F5A=f"{pool(T(FB, vc), T(FA, vc))[1]}/{pool(T(FB, vc), T(FA, vc))[0]} p={pC:.4f}",
                          valC2A_sur_C2A_circulaire=f"{cc_[1]}/{cc_[0]}", valF5A_sur_F5AB_circulaire=f"{fb[1]}/{fb[0]}"))
out = os.path.join(root, 'out_v2'); os.makedirs(out, exist_ok=True)
cols = list(rows[0])
with open(os.path.join(out, 'table.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(cols) + '\n')
    for r in rows: fh.write('\t'.join(str(r[c]) for c in cols) + '\n')
cc = list(confl[0])
with open(os.path.join(out, 'conflits.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(cc) + '\n')
    for r in confl: fh.write('\t'.join(str(r[c]) for c in cc) + '\n')
# couverture
tokC = collections.Counter(t[0] for t in C2[1])
lv = collections.Counter(r['niveau'] for r in rows)
lvC = collections.Counter(r['niveau'] for r in rows if r['dans_C2A'] == 'oui')
def covtok(sel): return sum(n for g, n in tokC.items() if sel(g))
ntok = sum(tokC.values())
d = dict(codes_table=len(rows), codes_C2A=len(tokC), jetons_C2A=ntok,
         codes_F5A_Kab=len(KF), codes_KA=len(KC), codes_KJ=len(KJ),
         C2A_dans_F5A=sum(1 for g in tokC if g in KF), C2A_dans_KA=sum(1 for g in tokC if g in KC),
         niveaux_table=dict(lv), niveaux_codes_C2A=dict(lvC),
         relations_table=dict(collections.Counter(r['relation'] for r in rows)),
         relations_C2A=dict(collections.Counter(r['relation'] for r in rows if r['dans_C2A'] == 'oui')),
         jetons_C2A_valeur_retenue=covtok(lambda g: any(r['code'] == g and r['valeur'] for r in rows)),
         jetons_C2A_sur_ou_probable=covtok(lambda g: any(r['code'] == g and r['niveau'] in ('sûr', 'probable') for r in rows)),
         jetons_C2A_sur=covtok(lambda g: any(r['code'] == g and r['niveau'] == 'sûr' for r in rows)),
         codes_v086=len(v086))
json.dump(d, open(os.path.join(out, 'stats.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(d, ensure_ascii=False, indent=1))
