"""Assemble keys/INDE1766-consolidee-v2.tsv à partir de out/table.tsv (v1) et out_v2/table.tsv (v2 : A + 088 arbitrée).
Règle : un code dont AUCUNE occurrence n'est dans la vue 088 arbitrée garde sa ligne v1 (pas de nouvelle preuve ; les p changent seulement par le taux de base).
Les autres prennent le niveau v2 (mêmes règles, mêmes seuils que v1). usage: python3 -I build_v2_table.py [VERIFICATION_DIR] (reads keys/INDE1766-consolidee.tsv and consolidation/out*/, writes consolidation/INDE1766-consolidee-v2.tsv)"""
import sys, os, csv, re
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')  # default: the verification folder, relative to this script
def load(p): return {r['code']: r for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t')}
v1 = load(os.path.join(root, 'consolidation/out/table.tsv')); v2 = load(os.path.join(root, 'consolidation/out_v2/table.tsv'))
occ88 = {}
for l in open(os.path.join(root, 'consolidation/inputs/C2099_H088_arbitre.txt'), encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    for t in l.split('|', 1)[1].split(): occ88[t] = occ88.get(t, 0) + 1
# désaccords Fable / précédent (COMPARAISON-FABLE.md §3-5) : code -> note
C = {}
def add(codes, note):
    for c in codes.split(): C.setdefault(c, []).append(note)
add('674 671', 'R10 n7 674|671: Fable plus probable, 674 utilisé dans le test v2')
add('49 19', 'R16 n1 49|19: précédent plus probable (19) ; ligne R16 exclue du test (gloss contestée)')
add('439', 'R08 n8 439?: appartient au cachet, absent du test')
add('843 543', 'R08 n9 843|543: précédent plus probable (faible), position exclue du test')
add('622 642', 'R09 n9 622|642: non arbitré, position cachée exclue')
add('345 845', 'R12 n3 345|845: non arbitré, position exclue du test (845 reste attesté ailleurs)')
add('684 644 694', 'R15 n4 684|644|694: non arbitré, position exclue du test')
add('38 3', 'R19 n1 38?|3?: non arbitré, position exclue')
add('268 261 581', 'R19 interligne 268?|261 + 581: non arbitré, positions exclues')
add('794 294', 'R19 n6 794|294: lecture principale identique, 794 gardé')
add('482 646 43 849 748 363 138 647 110', 'R03 gloss (est M.|le S.): Fable plus probable (faible) ; ligne exclue du test')
add('49 19 104 150 173 385 491 810 646 616', 'R16 gloss (en commun|ennemis; Dieu|J\'aime): contestée ; ligne exclue du test')
add('843 268 622 233 367 794 516 109 308 779', 'R06 gloss ouverts|souvent: précédent plus probable ; ligne gardée')
add('296 738 262 410 584 425 268 38 781', 'R17 gloss Comptoirs|Troubles: précédent plus probable (net) ; ligne gardée (gloss pas strictement code à code)')
add('38 479 410 584 425 268 543 794', 'R08 gloss: les deux lisent troubles ; ligne gardée')
src = [l for l in open(os.path.join(root, 'keys/INDE1766-consolidee.tsv'), encoding='utf-8') if not l.startswith('#')]
hdr = src[0].rstrip('\n').split('\t')   # colonnes v1
extra = ['niveau_v1', 'valeur_v1', 'occ_088', 'changement_v2', 'source_v2', 'contest_088']
out = []
for c in sorted(set(v1) | set(v2), key=int):
    a = v1.get(c); b = v2[c]
    o = occ88.get(c, 0)
    use = b if (o > 0 or a is None) else a
    row = {k: use.get(k, '') for k in hdr if k != 'group'}
    row['value'] = use['valeur']
    row['niveau'] = use['niveau'] if use['niveau'] != 'sans-valeur' else 'sans-valeur'
    nv1 = a['niveau'] if a else 'absent'; vv1 = a['valeur'] if a else ''
    if a is None: chg, s = 'nouveau', f"code vu seulement en 088 arbitrée ({o} occ), aucune valeur F5A/K_A : pas de valeur"
    elif o == 0: chg, s = 'inchangé', 'aucune occurrence dans la 088 arbitrée : ligne v1 reprise'
    elif (use['niveau'], use['valeur']) == (nv1, vv1): chg, s = 'inchangé', f"088 arbitrée consultée ({o} occ) : niveau et valeur identiques, test A+088 c={use['conc_C2A']}/{use['occ_C2A']} p={use['p_C2A']}"
    else: chg, s = f"{nv1}->{use['niveau']}", f"test de fenêtre A+088 arbitrée (mêmes seuils que v1 : sûr p<=0.002, probable p<=0.02) c={use['conc_C2A']}/{use['occ_C2A']} p={use['p_C2A']} ; K_AB n'a pas vu C2 99, test indépendant"
    d = dict(group=c, **row, niveau_v1=nv1, valeur_v1=vv1, occ_088=o, changement_v2=chg, source_v2=s, contest_088=' ; '.join(C.get(c, [])) or '-')
    out.append(d)
allc = hdr + extra
head = ['# Table « Inde 1766 » consolidée v2 — K_AB de F5A 45 + C2 99 portion A + vue 088 ARBITRÉE (lecteur précédent + lecture Fable à l\'aveugle ; lecture-fable-088/COMPARAISON-FABLE.md). 21/12/2026. BROUILLON NON GELÉ POUR MESURE ; la v1 (keys/INDE1766-consolidee.tsv) est inchangée.',
        '# DÉCLARATION : la vue 088 est GRILLÉE (déjà mesurée à S=0,49 avec K_AB, voir MESURES.md) ; ici elle sert de matériel d\'apprentissage d\'une clé partielle publiée. Aucune mesure de cette table n\'existe ; ne jamais la mesurer sur 088.',
        '# Règles et seuils identiques à v1 (CONSOLIDATION.md), corpus C2 99 = A + 088 arbitrée. Codes sans occurrence en 088 : ligne v1 reprise. Les colonnes occ_C2A / conc_C2A / p_C2A des lignes mises à jour comptent A+088 (fenêtres d\'une même ligne non indépendantes : p indicatifs).',
        '# value vide = non tranché ou sans valeur : à IGNORER par tout script de mesure. Colonnes finales : niveau_v1, valeur_v1, occ_088, changement_v2, source_v2, contest_088.']
with open(os.path.join(root, 'consolidation/INDE1766-consolidee-v2.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(head) + '\n' + '\t'.join(allc) + '\n')
    for d in out: fh.write('\t'.join(str(d.get(k, '')) for k in allc) + '\n')
import collections
print(len(out), collections.Counter(d['niveau'] for d in out)); print(collections.Counter(d['changement_v2'] for d in out))
