# Avenant udlap-guerrero2 (31/12/2026), écrit et haché AVANT l'ouverture des scans

## Question
La table Guerrero de #5680 (24 nombres, lignes GRO de `values_1910.tsv`, SHA-256 ae7ef41ceaf11da98bc45f18c2f206cac21524152769dfc64eb3beb67dfb9f5c) vaut-elle pour quatre autres télégrammes ?
Le verdict du lot 1 (commit 0aec7fbc5dd, folio 4566 : critère non atteint, 14/14, écart 0,286 pour 0,30) reste ce qu'il est.

## Pièces
1902 (Chousal à Flores, 18/06/1910), 1965 (Flores à Chousal, 20/06), 2094 (Flores à Chousal, 25/06), 4713 (Flores à Díaz, 21/11, un seul feuillet).
2716 (Flores à Díaz, 28/07) et son clair 2681 : seulement si les scans arrivent. Paire traitée à part, exploratoire, jamais ajoutée à la mesure principale.

## Ce que je sais déjà
Les deux tables et le lot 1. Par la consigne : les clairs des quatre pièces (textes de la page UDLAP), des comptes approchés (13, 9, 30 et 25 groupes), et que 1902 est glosé, 4713 en partie. Aucun nombre de ces pièces. Aucun de ces scans n'a été ouvert.
Les folios n'ont pas été trouvés dans targets/, research/, catalogue.json ni leads.json de origin/main.

## Copies
Deux copistes séparés, un arbitre : agents neufs, sans clé, sans clair de la notice, sans nombre connu. Les mots écrits entre les lignes sont sur les feuilles : ils les VOIENT, et les copient dans un fichier à part.
Aucun nombre corrigé d'après le sens. « ? » = douteux, compté. « . » = chiffre perdu, groupe sans valeur.

## Appariement nombre / mot
Un quatrième agent neuf, sans aucune table, reçoit la copie arrêtée, les gloses et le clair de la notice. Il donne à chaque groupe un mot ou une syllabe :
- `gloss` : le mot est écrit sur la feuille avec ce groupe ;
- `record` : pas de glose, mais l'ordre du clair et les groupes voisins ne laissent qu'une place ;
- `none` : pas de mot sûr. Rien n'est deviné.
Forme de base : verbe -> infinitif, pluriel -> singulier, féminin -> masculin, Ud -> usted, Sr -> señor. Syllabes telles quelles. Copie et paires sont hachées avant la mesure.
Si la glose et la notice diffèrent, la glose de la feuille est gardée et l'écart est dit.

## Mesure (`measure2.py`), une seule fois
- PRINCIPALE : table des 24 nombres, sans réglage, les quatre pièces ensemble. Cas = groupe dont le nombre est dans la table et qui a un mot. S = accords / cas.
- Témoins : 200 permutations des mots entre les groupes, graine 19100620.
- Atteint si S >= 0,85 ET S >= meilleur témoin + 0,30, avec au moins 12 cas. Moins de 12 cas : pas de verdict, ni réussite ni échec.
- Le nombre de cas et les témoins seuls sont calculés avant (mode `control`).
- Cette mesure n'est PAS celle du lot 1 (qui suivait les groupes le long du clair). Ses témoins sont plus bas, donc le critère est plus facile à atteindre : sur les paires connues du lot 1, elle donne 44/44 et un meilleur témoin de 0,09. Les deux verdicts ne se comparent pas.

## Exploratoire, annoncé comme tel, sans effet sur le verdict
1. La table de 140 nombres (24 + les 116 valeurs du lot 1, SHA-256 e18324bcf67467289ac68afe938e17fa55d2bf801e100f1c4bf4177b6f2b182a), et les 116 seules.
2. Compte strict : seulement les mots écrits sur la feuille (`gloss`). Un clair donné par la notice est un clair du même message ; le compte strict est mis à côté.
3. Constantes : valeur = table de 1886 au nombre n - 1706 pour n de 1856 à 2094, n - 1835 pour n de 3170 à 7891 (étendue vue au lot 1). Sur tous les groupes, puis sur les nombres absents des 140 : c'est là seulement que l'essai est neuf.
4. Résultats par pièce, avec le sens (vers ou depuis Mexico).

## Après
Aucune table retouchée. Valeurs nouvelles dans une liste à part. Désaccords signalés, jamais corrigés. Un échec est publié tel quel. Lectures d'agents Claude, sans relecture humaine. Les clairs viennent de la feuille ou d'UDLAP : des paires pour la clé, pas des lectures nouvelles.
