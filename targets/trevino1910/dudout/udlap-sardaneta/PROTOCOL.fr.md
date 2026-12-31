# Protocole udlap-sardaneta (écrit et haché avant l'ouverture de toute image)

Déjà connu : le brief. Il donne 23 groupes pour 1575, les 16 premiers groupes de 5085 et cinq mots du clair de 1575.
Essai déclaré (essai/explo.txt) : ces 39 groupes passés dans toutes les tables publiées de targets/*1909-1911* et berriozabal1896 ; aucune ne donne un texte suivi, à l'œil.
Il n'y a donc pas de table extérieure de référence : la table se tire de la première partie de 5085 et se mesure sur la seconde.

1. Copies : pour chaque feuille, deux copistes (agents séparés, contexte neuf) copient groupes et mots en clair, puis un arbitre aveugle.
   Aucun ne reçoit les groupes de 🔎, le brief, la notice ou une table. Un groupe douteux finit par « ? », un groupe illisible s'écrit « ?? ».
2. Clair : texte de la notice UDLAP (champ Contenido), copié à part par un agent qui ne copie pas les groupes, sans correction.
   Si la notice complète de 5085 n'est pas lisible dans les fichiers locaux, la mesure n'est PAS lancée ; on gèle les copies et on dit ce qu'il faut ouvrir.
   Le clair ne se reconstitue jamais à partir des groupes.
3. Feuilles arbitrées et clairs hachés avant la mesure. Aucune correction ensuite avant la mesure.
4. Mesure unique et décisive (mesure.py, haché ici) sur 5085. Réserve : seconde partie des groupes, à partir du début de la suite chiffrée
   le plus proche de la moitié (entre 40 % et 60 %), sinon à la moitié exacte. Table apprise sur la première partie seulement,
   par alignement avec la notice, les mots en clair servant de repères ; ch, ll, rr peuvent valoir un seul groupe.
   S = groupes réservés en accord / groupes réservés qui ont une valeur. ATTEINT si S >= 0,85 ET S >= meilleur témoin + 0,30
   (200 tables, mêmes nombres, valeurs mélangées, graine 19101125) ET au moins 20 groupes réservés ont une valeur.
   À côté : part des accords sur tous les groupes réservés.
5. 1575 : trop court. mesure_1575.py applique la table de tout 5085 : chiffre descriptif, sans verdict, et seulement si le clair de 1575 couvre les groupes.
6. Après la mesure, sans changer le verdict : table nombre -> lettre de toute la paire, avec le nombre d'occurrences ; valeurs comparées
   aux tables publiées (confirmée, nouvelle, contradictoire). Aucun trou rempli par une formule ou par une rangée.
7. Limite connue : la copie des nombres peut voir les mots en clair et d'éventuelles gloses de la feuille.
8. Tout résultat est rapporté tel quel, échec compris. Lectures de modèles Claude, sans relecture humaine.
