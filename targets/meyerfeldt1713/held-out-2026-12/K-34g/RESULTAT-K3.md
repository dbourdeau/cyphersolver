# Résultat : 3e mesure sur portion tenue à l'écart, page 34 feuillet gauche (pièce K, Douplet du 28 nov./8 déc. 1712)

**Verdict lecteur A : critère atteint. Verdict lecteur B : critère atteint.**

Protocole : PREREG-K3.md (ebcd0483…), clair, clé et outil inchangés (clair_K.txt 2b6219a4… ; key.tsv 756b750d… ; gel/mesure_I.py d73c9d45…) ; règle des BS de l'AVENANT-K2-1 (0785f605…) appliquée identiquement. Sommes du gel vérifiées avant la mesure : toutes OK, aucun écart (LOG.md). Lectures : gel/pretraite/ (identiques aux brutes, aucun `|` seul). Une exécution par lecteur (run_K3.sh, INPUTS.sha256 écrit avant), aucune relance, code retour 0 ; sorties : RESULTAT-brut-A.txt, RESULTAT-brut-B.txt.

## Mesures officielles (faits)
| | Lecteur A | Lecteur B |
|---|---|---|
| Signes / jokers / caractères décodés | 447 / 1 / 451 | 451 / 4 / 458 |
| **S** (semi-global, HO = w, BS conservés) | **0,8891** (d = 50) | **0,8559** (d = 66) |
| 200 tables permutées : max / q99 / médiane | 0,2971 / 0,2722 / 0,2241 | 0,2926 / 0,2692 / 0,2225 |
| 200 chaînes mélangées : max / q99 / médiane | 0,2905 / 0,2860 / 0,2749 | 0,2969 / 0,2860 / 0,2751 |
| Rang de S parmi 201 (tables ; mélange) | 1 sur 201 ; 1 sur 201 | 1 sur 201 ; 1 sur 201 |
| Meilleur témoin W ; seuil W + 0,30 | 0,2971 ; 0,5971 | 0,2969 ; 0,5969 |
| S ≥ 0,65 ? / S ≥ W + 0,30 ? | oui / oui | oui / oui |
| Positions du clair alignées | 499 à 952 sur 1349 | 499 à 952 sur 1349 |
| **Verdict** | **critère atteint** | **critère atteint** |

## Rappel des mesures précédentes (toutes conservées)
1. Pièce I (étalonnage, un lecteur) : S = 0,7267, rang 1/201.
2. Pièce N, page 52 : A 0,4592, B 0,5541 ; critère non atteint (échec acquis).
3. Pièce K, page 33d : A 0,7975, B 0,8678 ; critère atteint (meilleur témoin 0,2810 / 0,2789).
4. Pièce K, page 34g (la présente) : A 0,8891, B 0,8559 ; critère atteint (meilleur témoin 0,2971 / 0,2969).

## Accord entre lecteurs
Sur les caractères décodés (Levenshtein global) : 93,5 % (distance 30 sur 458 ; descriptif/ACCORD-caracteres-posthoc.txt). Sur les codes, ligne par ligne : 419 identiques, 25 substitutions, 10 insertions/omissions, soit 92,3 % des positions alignées (par ligne de 78 % à 100 %). À titre de comparaison : 90,0 % à la page 33d, 53 % à la page 52.

## DESCRIPTIF POST HOC, sans effet sur le verdict (descriptif/DESCRIPTIF-posthoc.txt)
Calculé après le verdict ; il ne peut pas le modifier.
- (a) Tous les BS retirés (comme à K2) : A 0,6913 (W 0,2653), B 0,6710 (W 0,2690). Les deux restent au-dessus de 0,65 et de W + 0,30, contrairement à K2 où A tombait à 0,5898. Les BS retirés abaissent S de ~0,20, comme à la page 33d.
- (b) Seconde variante de chaque `{a|b}` : A 0,8825 (3 variantes), B 0,8600 (6 variantes).
- (c) Portion du clair : les deux lecteurs s'alignent sur les positions 499 à 952 de 1349, c'est-à-dire exactement à la suite de la portion de la page 33d (0 à 498) : début « dem Kinig Augustmensch… » (clair « Dem König August Mensch… »), fin « …von Berlin nach Mecklenburg zu seiner Armee Reise ». Le chiffré de la page 34g couvre ainsi le deuxième tiers environ du clair ; la suite du clair (à partir de 953) reste non mesurée.
- (d) Accord A/B signe à signe : voir ci-dessus ; substitutions A→B les plus fréquentes : CU→TK 6, DK→DM 3, LN→LY 2, BB→XB 2, LN→DS 2 (le reste 1 chacune).
- (e) Substitutions fréquentes décodage → clair aligné : lecteur A : RS (h) → t 26, HO (w) → v 6, LN (t) → s 3 ; lecteur B : RS (h) → t 26, TK (a) → u 6, HO (w) → v 6, DM (m) → k 3. Les autres cas sont uniques (liste complète dans le descriptif).
- Anomalie (hypothèse seulement, aucune correction appliquée) : RS, décodé h par la clé gelée, s'aligne sur t 26 fois et sur h 21 fois chez les deux lecteurs, comme à la page 33d (25-26 t, 31-32 h). Les deux pages concordent sur un signe RS ambigu entre t et h ; à vérifier sur les images (distinction graphique non lue ?), et la clé gelée reste inchangée. Autre régularité : HO s'aligne 6 fois sur w et 6 fois sur v. Chez B, TK → u 6 fois est un point de désaccord avec A (A lit CU là où B lit TK, 6 fois) : probablement une confusion de lecture, non une propriété de la clé.

## Écarts au protocole et limites
Aucun écart sur la mesure. Écarts sans effet : (i) le premier lancement de variantes_K3.py (descriptif) a échoué à cause d'un chemin de clé mal formé dans ma ligne de commande, il a été relancé avec le bon chemin ; la mesure officielle n'est pas concernée ; (ii) une commande `rm` a été saisie par erreur et bloquée par le système, sans effet (descriptif/err.txt, vide, est resté) ; (iii) la skill brice-cyber-expertise citée par AGENTS.md est introuvable à son chemin et n'a pas pu être lue. Limites : page unique (≈ 450 signes, 15 lignes) ; lecteurs non indépendants du protocole mais indépendants entre eux ; le clair est la copie moderne d'époque, non garantie sans erreur ; le résultat dit que le critère préenregistré est atteint sur cette portion, non que la pièce est « déchiffrée » ni que la clé est « validée » au-delà de ce critère.
