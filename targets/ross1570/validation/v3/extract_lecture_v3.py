# PREREG-v3 — extraction mécanique du déchiffrement v3 (f. 474) depuis LECTURE-v3.md (= extract_lecture.py de v2 + 3 règles v3).
# Usage : /usr/bin/python3 -I extract_lecture_v3.py LECTURE-v3.md > DECHIFFREMENT-v3.json
# Règles v3 ajoutées : (a) morceau « · » (séparateur W de Fable) supprimé ; (b) apostrophe « ' » (marque g) retirée des mots ;
#   (c) {X} avec X = une seule majuscule autre que I (codes D, V, K, N…) → jeton CODE (joker), comme ‹X› en v2 ;
#   (d) ‹qNN› (signe rejeté par la planche) → jeton CODE ; (e) élément « . » dans ‹…› omis comme « … ».
# Règles reprises de v2 (cf. PREREG-v2.md §2) :
#  - seules les lignes « Lnn … » de la section Texte sont lues ;
#  - un groupe ‹…›, {…}, […] est d'un seul tenant même s'il contient des espaces ;
#  - morceau = suite sans espace (après regroupement) ;
#  - « ‹…› » seul → supprimé (lacune de longueur inconnue) ;
#  - ‹X Y …› seul dont chaque élément fait 1 caractère → autant de jetons CODE (joker), « … » omis ;
#  - {a b} seul → jetons PROBABLE a, b ;
#  - morceau sans aucun de ‹ › { } [ ] → jeton SUR ;
#  - tout autre morceau → jeton NONSUR (texte = lettres a-z hors contenu des groupes ‹…› codes) ;
#  - « freind- » en fin de ligne + 1er morceau de la ligne suivante → un seul jeton, statut = le plus faible des deux.
import json, re, sys
src = open(sys.argv[1], encoding='utf-8').read()
lines = [l.replace("'", '') for l in src.splitlines() if re.match(r'^L\d\d ', l)]
def chunks(s):
    out, cur, depth = [], '', 0
    for ch in s:
        if ch in '‹{[': depth += 1
        if ch in '›}]': depth = max(0, depth - 1)
        if ch == ' ' and depth == 0:
            if cur: out.append(cur)
            cur = ''
        else:
            cur += ch
    if cur: out.append(cur)
    return out
def letters(s):
    s = re.sub(r'‹([^›]*)›', lambda m: '' if all(len(e) == 1 or e == '…' for e in m.group(1).split()) else m.group(1), s)
    return re.sub(r'[^a-z]', '', s.lower())
toks = []
for l in lines:
    L, body = l[:3], l[4:]
    cs = chunks(body)
    for i, c in enumerate(cs):
        core = c.strip('.,;:')
        hy = core.endswith('-') and i == len(cs) - 1
        core = core.rstrip('-')
        if core in ('‹…›', '', '·'):
            continue
        m = re.fullmatch(r'‹([^›]*)›', core)
        if m and all(len(e) == 1 for e in m.group(1).split()):
            for e in m.group(1).split():
                if e in ('…', '.'): continue
                toks.append({'L': L, 'st': 'CODE', 'src': '‹%s›' % e, 'w': ''})
            continue
        if re.fullmatch(r'\{[A-HJ-Z]\}|‹q\d\d›', core):
            toks.append({'L': L, 'st': 'CODE', 'src': core, 'w': ''}); continue
        m = re.fullmatch(r'\{([^}]*)\}', core)
        if m:
            for e in m.group(1).split():
                toks.append({'L': L, 'st': 'PROBABLE', 'src': '{%s}' % e, 'w': letters(e)})
            continue
        st = 'SUR' if not re.search(r'[‹›{}\[\]]', core) else 'NONSUR'
        toks.append({'L': L, 'st': st, 'src': core, 'w': letters(core) if st != 'SUR' else re.sub(r'[^a-z]', '', core.lower()), 'hy': hy})
# jonction des coupures de fin de ligne
out = []
for t in toks:
    if out and out[-1].get('hy') and out[-1]['L'] != t['L']:
        p = out.pop(); rank = {'SUR': 2, 'PROBABLE': 1, 'NONSUR': 0, 'CODE': -1}
        st = p['st'] if rank[p['st']] <= rank[t['st']] else t['st']
        out.append({'L': p['L'], 'st': st, 'src': p['src'] + '-|' + t['src'], 'w': p['w'] + t['w']})
        continue
    out.append(t)
for i, t in enumerate(out):
    t.pop('hy', None); t['id'] = i
print(json.dumps(out, ensure_ascii=False, indent=0))
