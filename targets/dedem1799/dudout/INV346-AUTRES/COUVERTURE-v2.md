# Couverture de la table N24 v2 sur les autres chiffres de inv. 346 (01/12/2026, Claude Opus)

Méthode : transcriptions **à l'aveugle** (aucune table ouverte pendant la lecture), **gelées** (GEL-*.sha256) AVANT tout calcul ;
calcul par script sur les **groupes seulement** (chiffres + marque ; aucune valeur appliquée, aucun texte produit).
Table : `../N24/table-N24-v2.tsv` (353 entrées). « Plafond » = part des groupes présents n'importe où dans N24 (si toute la lettre N24
était résolue). Images NA privées ; recadrages sous SPOF_2 `na-20108-346/_travail/` (a_*, b*_*).

| lettre (scan, date) | langue du clair voisin | groupes | v2 ch+marque | v2 sûr+prob | v2 chiffres seuls | plafond N24 ch+m |
|---|---|---|---|---|---|---|
| R1895 (XVIII, 07/1799) | NL | 385 | 22 (5.7 %) | 16 (4.2 %) | 61 (15.8 %) | 70 (18.2 %) |
| A5 0508-0509 (03/12/1798) | NL | 354 | 33 (9.3 %) | 25 (7.1 %) | 58 (16.4 %) | 72 (20.3 %) |
| N24b 0658 (10/08/1799) | NL | 153 | 13 (8.5 %) | 13 (8.5 %) | 28 (18.3 %) | 28 (18.3 %) |
| XXV 0670 (25/09/1799) | NL | 69 | 5 (7.2 %) | 4 (5.8 %) | 11 (15.9 %) | 12 (17.4 %) |
| XXIX 0688 (18/11/1799) | NL | 102 | 5 (4.9 %) | 4 (3.9 %) | 11 (10.8 %) | 18 (17.6 %) |
| N30 0078 (30/07/1800) | NL | 98 | 6 (6.1 %) | 5 (5.1 %) | 14 (14.3 %) | 18 (18.4 %) |
| N32 0083 (20/08/1800, échant.) | NL | 99 | 7 (7.1 %) | 6 (6.1 %) | 14 (14.1 %) | 16 (16.2 %) |
| 0314 (même feuille que 0379, 1802) | NL | 73 | 5 (6.8 %) | 5 (6.8 %) | 12 (16.4 %) | 13 (17.8 %) |
| N33 0464 (04/10/1802, échant.) | NL | 82 | 4 (4.9 %) | 3 (3.7 %) | 17 (20.7 %) | 13 (15.9 %) |

(0379 = même feuille que 0314, rescannée : vérifié sur 3 lignes ; seul écart de lecture, 86 → 86" en i04. N32 0083 et N33 0464 = échantillons :
la suite en 0084 / 0465-0468 n'est pas transcrite.)

## Même système que N24 ?
Indice de recouvrement normalisé (occurrences des groupes de X présents dans Y, pour 1 000 groupes distincts de Y ; hasard uniforme sur
~5 000 groupes possibles ≈ 0,2) :

| lettre | vs N24 (français) | vs autres lettres NL 1798-1802 (moyenne) | vs N33 1802 |
|---|---|---|---|
| N24(fr) | - | 0.59 | 0.36 |
| R1895 | 0.49 | 1.58 | 0.55 |
| A5 | 0.55 | 1.64 | 0.35 |
| N24b | 0.50 | 1.42 | 0.33 |
| XXV | 0.47 | 1.37 | 0.54 |
| XXIX | 0.48 | 1.54 | 0.12 |
| N30 | 0.50 | 1.42 | 0.38 |
| N32 | 0.44 | 1.43 | 0.51 |
| 0314 | 0.48 | 1.17 | 0.17 |
| N33-1802 | 0.43 | 0.44 | - |

**Lecture :**
1. **Toutes les lettres néerlandaises 1798-1802 (A5, R1895/XVIII, N24b, XXV, XXIX, N30, N32, 0314) partagent un même vocabulaire de
   groupes** (indice 1,2-1,6 entre elles), environ **3 fois plus** qu'avec N24 (0,45-0,55). Mêmes marques (x ~ " =), même indicatif 432
   en tête (A5, N24b, R1895), même paire finale sans marque (A5 « 340 410 », N24b « 318 325 », XXV « 132x 343 ») : **même système que N24**,
   mais les lettres en néerlandais emploient la **partie néerlandaise** du code (syllabes/mots NL), alors que N24 (en français) emploie la
   partie française. D'où des couvertures de 5-9 % (ch+marque) et un plafond de 16-20 % pour toutes, R1895 compris (5,7 % avec v2, plafond 18,2 %).
2. **N33 (Belgrade, 04/10/1802, à van der Goes)** : nouvelle marque « ^ » (chevron), séparateurs en virgules, autre main ; recouvrement
   aussi faible avec les lettres NL qu'avec N24 (0,44) → **probablement un autre code (ou une révision de 1802)**. À confirmer sur 0465-0468.
3. **Aucune lettre n'atteint 40 % → étape 3 (PREREG + application) non déclenchée.** Meilleure : A5 0508-0509 (9,3 %).

## Piste ouverte (non exploitée, à décider)
En 0509, page de droite, une **lettre en clair néerlandais de même date (Pera, 3/12/1798) et même destinataire** (« aan de Leden uitmakende
het Uitvoerend Bewind », reçue le 9/01/1799) suit le chiffre A5 (« Met de uiterste aandoening bevindende… », vue en vignette seulement,
non lue). Numéros d'entrée différents (« Secr. N° 1 » pour le clair, « N° 2 » pour le chiffre) : soit deux lettres distinctes du même jour,
soit le clair/la minute de A5. Si c'est le clair de A5, l'alignement donnerait la **partie néerlandaise** du code, celle de R1895 et de
toutes les lettres 1798-1802. Protocole proposé : PREREG (critère « même lettre » sur la longueur et des ancres de noms propres
Bataafsche Republiek / Porte / Engelschen, prédéclarées), lecture du clair, une passe.
