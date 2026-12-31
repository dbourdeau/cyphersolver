# Protocole udlap-4516 (écrit et haché avant l'ouverture de toute image et avant toute transcription)

Déjà connu : le brief. Il donne les 26 premiers groupes selon 🔎, la glose « g » sous 19, le début et la fin du clair de la notice,
et la clé attendue (berriozabal1896). La clé et le début du clair ont donc déjà été vus ensemble : ce n'est pas une découverte à l'aveugle.

1. Transcription : deux copistes (agents séparés, contexte neuf) copient la feuille : groupes, mots en clair, lettres au crayon.
   Ils ne reçoivent ni la clé, ni la notice, ni les groupes de 🔎. Un troisième agent, tout aussi aveugle, arbitre sur l'image seule.
   Copies et fichier arbitré hachés avant la mesure. Un groupe douteux finit par « ? », un groupe illisible s'écrit « ?? ».
2. Clair : texte de la notice UDLAP, copié à part par un agent qui ne copie pas les groupes, sans correction. Haché avant la mesure.
3. Clé : targets/berriozabal1896/key.tsv de main, telle quelle. Aucune valeur ajoutée (ni PR #5656, ni gloses de 4516).
4. Mesure unique (mesure.py, haché avec ce protocole). La feuille arbitrée (groupes et mots en clair) est alignée sur les lettres
   de la notice : coût 1 par différence, insertion ou omission, bouts de la notice libres ; à coût égal, le plus d'accords de groupes.
   S = groupes en accord / groupes qui ont une valeur dans la clé. Les groupes douteux comptent avec leur meilleure lecture ; « ?? » n'a pas de valeur.
   La part des groupes sans valeur est donnée à côté, et S2 = accords / tous les groupes, en secondaire.
   ATTEINT si S >= 0,85 ET S >= meilleur témoin + 0,30 ; témoins = 200 clés, mêmes nombres, valeurs mélangées (graine 19101118).
   Secondaire non décisif : S à partir du 27e groupe, partie que le brief ne donnait pas.
5. Après la mesure, sans changer le verdict : table groupe -> lettre tirée de la paire. Valeur nouvelle si le nombre n'est pas dans la clé ;
   confirmée si la lettre est la même ; contredite sinon. Aucune valeur par formule ou par rangée. Nombre d'occurrences donné.
6. Compte final : mots chiffrés de la notice dont tous les groupes ont une valeur juste, par la clé de 1896 seule, puis avec les valeurs
   de la paire (circulaire, dit comme tel).
7. Tout résultat est rapporté tel quel. Lectures de modèles Claude, sans relecture humaine.
