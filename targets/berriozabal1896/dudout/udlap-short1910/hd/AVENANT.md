# Avenant udlap-courts : 2e passe sur les scans HD (écrit et haché avant l'ouverture des scans)

La mesure de la PR #5681 (copies faites sur captures de 239 px de large) reste telle quelle. Ceci est une seconde mesure, publiée à part.

**Déjà connu.** Les trois clairs, les copies et le résultat de la 1re passe. Je sais donc quelles lectures rendraient les tables plus régulières ; pour
cette raison je ne tranche aucun groupe. Seuls les copistes et l'arbitre, neufs, lisent les chiffres ; ils ne reçoivent ni la 1re passe, ni les
notices, ni les clés, ni la liste des doutes ci-dessous. Les lettres au crayon de 2822 et 1838 restent sous leurs yeux.

**Ce que les scans doivent lever (20 groupes, place : lecture gelée ou autre lecture).**
- 2822 : 3:4 15 ou 18,16 ; 3:5 44 ou 04,94 ; 4:1 59 ou 19,56 ; 4:2 13 ou 18 ; 4:4 52 ou 53 ; 5:1 25 ou 35 ; 5:7 53 ou 52 ; 5:8 35 ou 25 ; 5:10 66 ou 06,68 ;
  5:12 38 ou 28 ; 5:14 53 ou 52. En plus, sans doute gelé mais dans des paires contradictoires : 3:3 43 (ou 42), 4:5 49, 4:7 43, 4:8 et 5:13 56.
- 2445 : 2:2 61 ou 51 ; 2:3 96 ou 95 ; 3:3 12 ou 13 ; 3:6 59 ou 29,39.
- 1838 : 2:4 85 ou 75,35 ; 2:6 65 ou 63,55 ; 2:7 39 ou 29 ; 3:2 59 ou 50 ; 3:7 25 ou 35,45 ; et la marge droite après 2:11 : groupe perdu ou non.

**Règles.**
1. Deux copistes neufs copient les trois feuilles entières ; un arbitre neuf tranche désaccords et doutes sur l'image. Gel SHA-256 avant la mesure.
2. measure.py, lib.py, clairs, tables, graine et critère de la 1re passe, sans changement (S >= 0,85, S >= meilleur témoin + 0,30, au moins
   12 groupes évaluables). Seuls gel/ et decisions.tsv changent. Une seule exécution.
3. Le nombre de groupes évaluables dépend de la copie : il est recalculé et donné (power.py, après le gel, avant la mesure). Une feuille de 15 ou 18
   groupes peut rester sous 12 pour la clé de 1896 ; dans ce cas, toujours pas de verdict.
4. Si une feuille n'a plus un groupe par lettre (groupe en plus ou en moins), elle n'est pas mesurée place à place : l'écart est signalé, pas réparé.
5. Comparaison publiée : chaque groupe changé entre les deux passes, chaque doute levé ou non, et les paires contradictoires avant et après.
6. Aucun trou rempli par la structure. Un groupe contradictoire reste tel que lu. Résultat publié tel quel. Modèles Claude, sans relecture humaine.
