# Protocole, système X (03r, 09r), écrit avant toute attaque (23/12/2026)

## Ce qui est déjà connu à cet instant
- Deux relevés aveugles gelés (releves.sha256) : 1400 signes sur 1408 identiques.
- Essai négatif de Jason Alan Merchant (10/12/2026), fait sur l'ancienne transcription où 7/9 et 9/4 étaient mêlés.
- J'ai vu les deux pages et leurs petites lettres. Observations faites à l'œil, avant ce fichier : 06 surmonté de r, 41 surmonté de n, 7 de a, 45 de c, 8 de i ; dans « 0 3x^r 6 » et « 4^n 3x 1 » les signes barrés 2x/3x semblent être des nuls. Aucun texte décodé, aucun calcul de clé.

## Données
- Lecture commune A/B ; désaccord de forme : arbitrage par la forme ; doute maintenu = coupure.
- CONSTRUCTION = 03r (27 lignes). TENU À L'ÉCART = 09r entier (13 lignes) : aucune statistique ni recherche de clé avant la mesure, à part les comptages de signes de fusion.py déjà faits.

## Modèle
Substitution à codes de 1 ou 2 chiffres comme le système Y, plus longue correspondance ; 4- 2- 3- 5- = signes propres ; clair et taches = coupures ; | et . ignorés. Variante 1 : 2x 3x nuls. Variante 2 : 2x 3x signes propres. Pas d'autre variante sans avenant daté.
Recherche automatique (recuit) sur 03r : log P(clair) par 4-grammes italiens (it_nunz_clean.txt), coût des homophones et coût par code de deux chiffres. SANS les petites lettres, qui servent ensuite de contrôle ; une deuxième passe peut les utiliser (à déclarer).

## Témoins du solveur
8 chiffrés synthétiques de même longueur (texte italien écarté du modèle de langue, clé aléatoire du type Y). Le solveur est jugé capable si au moins 5 sur 8 sont lus à 90 % des lettres. Sinon, un échec sur X n'est pas concluant. Témoin négatif : 03r aux signes mélangés.

## Porte, puis une seule mesure
Porte : la clé donne sur 03r un italien suivi sur plusieurs lignes. Sinon 09r reste intact et le résultat est « test non passé ».
Mesure unique sur 09r, clé gelée par SHA-256 : M = part des lettres couvertes par des mots italiens de 3 lettres ou plus (fonction cover et lexique de measure_1555.py), contre 200 clés aux valeurs permutées (graines 0 à 199).
SUCCÈS si M > maximum des témoins ET M >= 0,60. Sinon ÉCHEC, aucune lecture proposée. Pas de seconde mesure.
Les petites lettres de 09r ne servent pas à construire ; accord compté après la mesure.
Compte en mots (sûrs, probables, trous) seulement après un succès ; « lu » seulement à 95 % de mots sûrs.
