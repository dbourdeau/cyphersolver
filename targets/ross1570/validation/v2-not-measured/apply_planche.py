# PREREG-v2 — application MÉCANIQUE des réponses de la planche ross-0412 (aucune autre modification possible).
# Usage : /usr/bin/python3 -I apply_planche.py "<texte « Ross : 1 f2, 2 f1, … » copié par Brice>" <dossier-prereg-v2>
# Entrées figées : DECHIFFREMENT-FIGE.json, PLANCHE-EFFETS.tsv, ../consensus.json, ../planche-0412/cle-PRIVEE-ross-0412.json
# Sorties : DECHIFFREMENT-APPLIQUE.json, consensus-v2.json, PLANCHE-APPLICATION.json
# Règles (PREREG-v2.md §1) :
#  R1 réponse fN → le signe est remplacé par la forme N (consensus-v2.json) ;
#  R2 « aucune », « impossible », « illisible », « pas un signe » → le signe devient ‹irrésolu› ;
#  R3 pas de réponse (« ? ») → rien ne change pour ce signe ;
#  R4 contrôles cachés (q08, q12, q19) : jamais appliqués au texte ; si 2 contrôles ou plus sont faux
#     (réponse ≠ forme attendue), TOUTES les réponses sont écartées et le déchiffrement figé reste tel quel ;
#  R5 effet sur les mots : seul le jeton désigné dans PLANCHE-EFFETS.tsv peut changer ; s'il est SUR et que la
#     réponse n'est pas la forme présupposée, il devient NONSUR (texte = colonne « si_autre » pour f1/f2, inchangé sinon) ;
#     un jeton n'est JAMAIS promu (NONSUR/PROBABLE/CODE → SUR impossible) ; aucun autre jeton ne change.
import json, re, sys, os, copy
ans_txt, D = sys.argv[1], sys.argv[2]
cle = json.load(open(os.path.join(D, '../planche-0412/cle-PRIVEE-ross-0412.json')))['questions']
cons = json.load(open(os.path.join(D, '../consensus.json')))
toks = json.load(open(os.path.join(D, 'DECHIFFREMENT-FIGE.json')))
eff = [l.rstrip('\n').split('\t') for l in open(os.path.join(D, 'PLANCHE-EFFETS.tsv'), encoding='utf-8') if l.strip() and not l.startswith('#')]
hdr, eff = eff[0], [dict(zip(eff[0], r)) for r in eff[1:]]
body = ans_txt.split(':', 1)[1] if ':' in ans_txt else ans_txt
ans = {}
for part in re.split(r',(?![^()]*\))', body):
    m = re.match(r'\s*(\d+)\s+(f\d|aucune|impossible|illisible|pas un signe|\?)', part.strip())
    if m: ans['q%02d' % int(m.group(1))] = m.group(2)
ctrl = {q: v for q, v in cle.items() if v['controle']}
faux = [q for q, v in ctrl.items() if ans.get(q, '?') != v['attendu_controle']]
rep = {'reponses': ans, 'controles_faux': faux, 'ecartees': len(faux) >= 2, 'changements_signes': [], 'changements_mots': []}
c2 = copy.deepcopy(cons); t2 = copy.deepcopy(toks)
if not rep['ecartees']:
    for e in eff:
        q = e['q']; a = ans.get(q, '?')
        if a == '?': continue
        L, i = e['ligne'], int(e['signe']) - 1
        old = c2[L][i]
        new = cle[q]['formes'][a]['forme'] if a.startswith('f') else '‹irrésolu›'
        c2[L][i] = new
        rep['changements_signes'].append([q, L, i + 1, old, new])
        if e['jeton_id'] != '-':
            t = t2[int(e['jeton_id'])]
            if a != e['forme_presupposee'] and t['st'] == 'SUR':
                t['st'] = 'NONSUR'
                if a.startswith('f') and e.get('si_' + a, '-') != '-': t['w'] = e['si_' + a]
                rep['changements_mots'].append([q, t['id'], t['src'], 'SUR→NONSUR', t['w']])
json.dump(t2, open(os.path.join(D, 'DECHIFFREMENT-APPLIQUE.json'), 'w'), ensure_ascii=False, indent=0)
json.dump(c2, open(os.path.join(D, 'consensus-v2.json'), 'w'), ensure_ascii=False, indent=0)
json.dump(rep, open(os.path.join(D, 'PLANCHE-APPLICATION.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(rep, ensure_ascii=False))
