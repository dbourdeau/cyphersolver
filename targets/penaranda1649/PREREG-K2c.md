# PREREG — validation de la clé K2c (Peñaranda 1649), mesure unique

Date : 08/12/2026, agent (fil 🔓 Déchiffrement), brief coordinateur du 08/12.
Rédigé AVANT toute ouverture de PARES 3939349 (OSUNA,CT.12,D.1, Peñaranda → Infantado, avr.-déc. 1650) : aucune image de 3939349 n'a été ouverte, listée en vignette ni regardée par moi (ni, d'après PROVENANCE.txt, par le fil 🔎).

## Objets gelés (SHA-256)
- Clé : `keys/K2c_penaranda1649_FROZEN.tsv` — 5f44e0a095bc4f0d4eed8fefafdb89520fc85e97ec3393fcb54fd67d00893b7d
- Outil de décodage et de score : `working-0812/tools/k2c.py` — 73d0cef29399c44fc05da91ff662cbb5d2ccaba06e80ce8481c04f019fc59de8
- Matériel d'apprentissage (3939339 + 3939341 + albornoz1648) : `working-0812/T-*-cipher.txt` et `T-*-plain-epoque.txt` (lettres A 13/11/1649, B [2?]/11/1649, C 4/12/1649, D 1/12/1649 p. 51). Ajustement en échantillon (non probant) : A 0,972 ; C 0,947 ; B 0,920 ; D p. 51 0,934.

## Portion de mesure (règle fixée avant de voir 3939349)
1. Ouvrir les vues de 3939349 dans l'ordre des numéros d'image et faire l'inventaire (lettres, parties chiffrées, déchiffrements d'époque).
2. Portion réservée = **la première lettre de 3939349 (ordre des images) dont le texte chiffré a un déchiffrement d'époque dans la même unité** (déchiffrement interlinéaire, marginal ou copie séparée). On prend **toutes ses lignes chiffrées**, du premier au dernier jeton, sans exception ni tri. Si elle n'est déchiffrée d'époque qu'en partie, on prend seulement les lignes chiffrées couvertes par ce déchiffrement, en bloc continu, à partir du début du chiffre.
3. Clair de référence = le déchiffrement d'époque correspondant, du mot qui rend le premier jeton chiffré au mot qui rend le dernier. Les passages écrits en clair dans l'original et recopiés dans le déchiffrement sont exclus des deux côtés.
4. Si aucune lettre de 3939349 n'a de déchiffrement d'époque : **pas de mesure**. Le résultat est « non mesurable », jamais un PASS.
5. Ordre de travail : (a) transcrire le chiffre de la portion, jeton par jeton, sans décoder, puis le hacher (SHA-256) ; (b) lire et transcrire le clair d'époque de la portion, le hacher ; (c) seulement alors décoder et mesurer, **une seule fois**. Les jetons absents de la clé décodent à vide. Aucune valeur ne sera ajoutée ni changée dans la clé gelée entre (a) et (c).
6. Écart prévisible, déclaré dès maintenant : l'inventaire (étape 1) oblige à voir les pages en clair et les pages de déchiffrement avant de transcrire le chiffre ; je ne lirai pas le déchiffrement mot à mot avant d'avoir haché la transcription chiffrée.

## Métrique
`k2c.py score` : texte décodé et clair mis en minuscules, accents retirés, ñ→n, ç→z, v/u→b, y/j→i, h supprimé, lettres hors a-z supprimées, lettres doublées réduites à une seule. Codes rendus par leur nom (ve, rey, señor, francia…) ; valeurs « | » et « , » = rien. Score S = LCS(décodé, clair) / longueur(clair).
Repliement orthographique choisi AVANT la mesure, appliqué de la même façon à la clé et aux témoins (variantes d'époque b/v/u, i/y/j, h muet, ç/z, consonnes doubles).

## Témoins
200 clés obtenues en permutant au hasard les valeurs des jetons de type L (lettres et syllabes) de la clé gelée ; jetons de type C (codes) inchangés ; graine **20261208**. Même métrique.

## Critère (fixé avant la mesure)
**PASS si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30.** Sinon ÉCHEC. Mesure unique, non rétroactive : la portion mesurée est grillée quel que soit le résultat. L'accord en mots est rapporté s'il est calculé, mais n'est pas décisif.

## Suite prévue
- PASS : lecture, avec la clé gelée et sans la modifier, des pièces de 3939349 sans clair d'époque (notation sûr / {probable} / [restitué] / ‹irrésolu› ; « lu » = ≥ 95 % de mots sûrs sur ≥ 300 caractères).
- ÉCHEC : rapporté tel quel, causes listées, pas de nouvelle mesure sur cette portion.
