# hop1689, protocole 2 (pièce sœur), écrit le 2026-12-24 01:37 CET
Aucune pièce sœur n'est connue à cette heure ; aucune recherche n'a été lancée depuis la clé v2.

## Clé
key_v2.tsv, tirée du clair de toute la pièce de 1689 (corps, A, B, C et D). **Non testée** : tout ce qui a servi à la faire est connu. Le calibrage sur D (calibrage_D.txt) vérifie seulement que la mesure tourne ; ce n'est pas un test.

## Recherche de la pièce
- Suites de nombres et de préfixes dans les transcriptions automatiques du Nationaal Archief 1.01.02 (API Open Archieven), années 1688-1702 d'abord, puis vues voisines de l'inv. 4033. Une page est retenue si ses nombres sont précédés de a, b, c, d ou f et si elle porte des groupes de la clé.
- Le clair n'est ni cherché ni ouvert avant le gel de la copie du chiffre.
- Si plusieurs pièces : la première mesurée est celle qui a le plus de groupes ; les autres sont listées avant la mesure.

## Mesure (une fois)
- Portion tenue à l'écart : toute la pièce sœur (aucun de ses groupes n'a servi à la clé).
- Chiffre copié par deux agents aveugles ; clair copié par un agent qui ne voit pas le chiffre et ne rend qu'une empreinte.
- Graphie : fold.py, appliqué de la même façon à la clé et au clair. Aucune règle ajoutée ensuite.
- measure2.py : part des groupes ayant une valeur dont le segment du clair est égal à la valeur, après alignement monotone ; 1 000 clés mélangées par classe, graine 1689. Ne compte que la partie du clair qui répond aux passages chiffrés ; bornes fixées à partir des mots écrits en clair autour du chiffre, notées avant le calcul.
- Réussi si accord >= 0,85 et >= meilleur témoin + 0,30. Couverture donnée à part (groupes sans valeur).
- S'il existe une pièce sœur sans clair connu : clé appliquée telle quelle, « decoded, not read », pas de mesure.
- Si aucune pièce sœur : arrêt, clé v2 « untested ».
