# Protocole, Noetzlin et Limantour 1904 (CEHM CDLIV.2a.1904.13)
Écrit le 23/12/2026 13:12:36 CET, avant tout calcul de score.

## Déjà vu (à dire dans tout rapport)
- Images 13.50 (chiffré et clair), 13.52 p. 2 (clair seul), 13.16 (chiffré, début de glose au crayon). Fiches CEHM de tout le dossier : résumés, dont le clair traduit de 13.42.
- Essai de code : les mots de 13.50 et 13.16 cherchés dans key_1908.tsv. 13.50 et 13.16 sont donc hors du test.
- Clé : targets/noetzlin1907/key_1908.tsv du dépôt, sha256 eb8c7c01099a916ffbe38621447312e399059cfff1a2114d7001380fdb09b594, non modifiée.

## Test 1 : la clé de 1908, telle quelle, contre les clairs d'époque de 1904
- Pièces : toutes les pièces du dossier où le même câble existe en code et en clair d'époque, sauf 13.50 et 13.16.
- Copies faites sur l'image, le chiffré d'abord, toutes les pièces, avant d'ouvrir les pages de clair autant que la page le permet. Copies gelées (SHA-256) avant la mesure.
- Mot compté : mot de code présent dans la clé et dont la ligne n'est pas « plain » (mot passé en clair). Les nombres et la signature ne comptent pas.
- Accord : une valeur de la clé se retrouve dans le clair, dans l'ordre du câble (alignement global qui maximise le nombre d'accords). Deux mots s'accordent s'ils sont égaux sans accents, ou s'ils ont 4 lettres au moins et partagent leurs max(4, longueur du plus court - 2) premières lettres.
- Principal : première valeur seulement (la plus fréquente). Secondaire : n'importe quelle valeur.
- Témoins : 2 000 clés aux valeurs mélangées entre les mots de code, même calcul (graine 1904).
- Réussite : accord principal >= 0,85 et >= meilleur témoin + 0,30. Une seule mesure. Entre les deux : « même code, valeurs en partie fausses ».

## Test 2 : la clé complétée par 1904
- Valeurs nouvelles tirées des paires ; chaque valeur porte sa pièce. Contrôle : une pièce retirée à la fois, sur les seuls mots nouveaux vus dans deux pièces au moins ; même règle d'accord.
- Application unique aux câbles sans clair. Compte strict en mots : sûr = mot de la clé gelée (ou mot en clair) ; tout le reste est un trou. Une forme déduite par famille ou par ordre alphabétique est une hypothèse, jamais comptée.
- « Lu » seulement à >= 95 % de mots sûrs et seconde copie concordante. La seconde copie n'est pas faite ici : au plus « décodé, non lu ».
- Descriptif : combien des 101 mots ouverts de 1907 et des 11 mots ouverts de 1900-1903 reçoivent une valeur.
