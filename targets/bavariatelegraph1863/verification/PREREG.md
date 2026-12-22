# PREREG — BayHStA Gesandtschaft Wien 1704/1705, code à 4 chiffres (22/12/2026)
## Déjà vu au moment du hachage
- Script de triage : listes de groupes de 1705 vues 329-330, 476-478, 546, 549-550 (lecture d'un agent précédent, non relue).
- Brief : v546 = 19 groupes, 6 couverts par les pièces 1705 ; 1704 v602 = brouillon du 30/12 avec clair français + ~20 groupes ; paires signalées v97-100, v172/187-188, v404, v539/542.
- NON vus : aucune image (1704 ni 1705), aucun clair, aucune transcription de 1704.
## Rôles
- Cible : 1705 v546. Quarantaine : 1704 v602 (chiffre ET clair), ouverte seulement après gel de la table et lecture (b) écrite.
- Pièce tenue à l'écart : première de la liste [v404 ; v539/542 ; v172/187-188 ; v97-100] qui porte chiffre + clair, >= 20 groupes. Son clair n'entre pas dans la table. Si c'est impossible : dit, pas de substitution après mesure.
- Table : toutes les autres paires, 1704 et 1705.
## Table
- Alignement monotone groupe -> valeur. Grades : S (sûr : >= 2 occurrences concordantes, ou une occurrence bornée par deux ancres sûres sans autre découpage possible), P (probable : une occurrence, découpage plausible), sinon absent.
- Un groupe à valeurs contradictoires est exclu et listé.
- Gel par SHA-256 de la table et de toutes les transcriptions (hors v602) avant (a), (b), (c).
## (a) Mesure, une seule fois
- score = (groupes couverts dont la valeur gelée se place dans le clair, en ordre monotone, après minuscules/sans accents) / (groupes couverts). Placement maximal (programmation dynamique).
- 200 témoins : valeurs de la table permutées entre groupes, graine 1705.
- Critère : score >= 0,85 ET >= meilleur témoin + 0,30, avec >= 10 groupes couverts. Moins de 10 : « non mesurable », quel que soit le score. Couverture rapportée à part.
## (b) v546
- Application de la table gelée : couverture, mots lus, trous. « Lu par la clé » seulement si >= 95 % des groupes sont couverts et que le texte a un sens. Aucun trou n'est comblé avec v602.
## (c) v602, séparément
- Le clair de v602 est-il celui de v546 ? Nombre d'unités contre 19 groupes ; groupes lus en (b) présents dans le clair en ordre monotone ; même calcul sur 200 tables permutées et sur les autres clairs disponibles. Comparer aussi les groupes chiffrés de v602 à ceux de v546.
- Verdicts : lu par la clé / connu par un brouillon d'époque / non lu.
## Limite
- Gel local seulement (rien n'est poussé) : ne satisfait pas la convention de gel distant de Daniel (PR #1014).
