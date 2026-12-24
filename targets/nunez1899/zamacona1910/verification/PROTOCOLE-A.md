# Protocole, câbles de l'Agence financière de Londres, 1910 (CEHM CDLIV.2a.1910.33)
Écrit le 2026-12-23 18:44:21 CET, avant tout score.

## Déjà vu
33.11 (4/2/1910, glosé) et 33.88 (9/3/1910, sans glose). 33.11 a montré igualo = Gobierno, corchado = autorizado, impulsarlo = hacerlo : 33.11 et 33.88 sont hors du test. Résumés CEHM de quelques fiches lus (33.29, 33.32, 33.42).

## Clé testée
La table 1899-1900 du dépôt, telle quelle : targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv, complétée par targets/nunez1899/key.tsv pour les mots absents de la première. Aucune valeur de 1910 n'y entre.

## Test 1 (clé de 1899-1900 contre les clairs d'époque de 1910)
- Pièces : tout câble du dossier 33 qui a une glose ou un clair d'époque, sauf 33.11 et 33.88.
- Mot compté : mot de code présent dans la clé (forme exacte sans accents). Les racines avec autre terminaison forment un compte secondaire.
- Accord : la valeur de la clé et celle de la glose sont égales sans accents, ou ont 4 lettres au moins et partagent leurs max(4, longueur du plus court - 2) premières lettres. Avec une glose mot à mot, comparaison directe ; avec un clair suivi, alignement global dans l'ordre.
- Témoins : 2 000 clés aux valeurs mélangées (graine 1910).
- Réussite : >= 0,85 et >= meilleur témoin + 0,30, avec au moins 25 occurrences. Une mesure.

## Test 2 (dictionnaire 1910 tiré des gloses)
- Une pièce retirée à la fois, sur les mots vus dans deux pièces au moins. Même règle d'accord.

## Application
- Une fois, aux câbles nus. Sûr = mot en clair ou mot de code dont la valeur vient d'une glose, d'un clair d'époque ou de la clé 1899-1900. Une valeur tirée du contexte est un trou. « Lu » : >= 95 % des mots et seconde copie aveugle concordante ; sinon « décodé, non lu ».
