# PREREG — table nombre→valeur apprise sur P109+P111, mesurée sur les gloses de P112 (Ericsbergsarkivet vol. 289, A0040370)

Rédigé le 2026-12-21T13:30:00Z (UTC), AVANT toute lecture des gloses de P112 (lignes [glose] des fichiers P112 de lecteurA/lecteurB). Voir LOG.md pour l'ordre et pour la divulgation d'exposition (quelques mots de gloses de P112 vus en prose dans TRIAGE.md / NOTES-LECTEUR-A.md).

## Nature de la mesure
FAIT : les gloses sont des annotations d'époque de main non identifiée (peut-être celle du déchiffreur : non établi). ANALYSE : une glose n'est pas un clair ; la mesure teste la cohérence d'une table avec une vérité extérieure PARTIELLE. Aucune lecture, aucun déchiffrement n'est revendiqué.

## Portion mesurée (règle mécanique, fixée avant P112)
Groupes de P112 où, pour les lecteurs A et B : (i) même suite de nombres, au même rang dans le flux de nombres de la page, tous nets (chiffres seuls, sans ? ni {a|b}) ; (ii) glose présente, sûre (sans ?, {}, |, +, (), « biffé », ni « — ») chez les DEUX ; (iii) glose identique après normalisation (casefold, suppression de « = » et des espaces). Les groupes découpés différemment par A et B sont donc exclus. Nombres en désaccord (consensus/desaccords.tsv) : exclus par (i). Borne calculée sur les NOMBRES seuls (sortie/bornes_P112_sans_gloses.txt) : 17 groupes à nombres nets identiques, 80 nombres, 42 connus de la table ; la portion finale sera plus petite (filtre glose).

## Modèle (appris sur P109+P111 seuls ; mêmes règles d'accord ; sortie/table_apprise.json)
(a) groupe d'un seul nombre = un mot (vote majoritaire, égalité = inconnu) ; (b) groupe de k≥2 nombres dont k = nb de lettres de la glose : alignement nombre↔lettre, vote majoritaire par nombre (égalité = inconnu) ; (c) autres groupes : non utilisés. Table : 4 mots, 43 lettres (11 groupes lettre à lettre, 4 mots, 6 groupes inexpliqués), apprise sur 21 groupes d'accord de P109+P111.
Décodage d'un groupe : k=1 → valeur de la table des mots, à défaut de lettres ; k≥2 → lettre de la table des lettres, par position. Nombre inconnu = joker (non compté). Notation (stricte, sans regarder la longueur de la glose avant de décoder) : chaque nombre connu est un point ; k=1 correct si valeur == glose ; k≥2 correct si longueur(glose)=k ET lettre(n)==glose[i] ; un nombre connu uniquement comme mot dans un groupe k≥2 compte connu et faux. Accord = corrects / connus. Couverture = connus / nombres.

## Validation croisée (étape 1, sortie/apprentissage_CV.txt)
109→111 : 11/17 = 0,647 (couverture 0,378 ; témoin max 0,471). 111→109 : 10/18 = 0,556 (couverture 0,383 ; témoin max 0,278). Poolé : 21/35 = 0,600 ; 200 témoins (valeurs permutées entre nombres, séparément pour mots et lettres, graine 20261221) : max 0,257, moyenne 0,074. 0,600 > 0,257 + 0,15 → mesure FAISABLE (seuil d'infaisabilité : ≤ meilleur témoin + 0,15). Limite : 35 nombres connus seulement.

## Critère (fixé ici, d'après la validation croisée)
Accord sur les nombres connus de P112 ≥ X = 0,45 ET accord ≥ max(200 témoins) + Y, Y = 0,15 ET au moins 10 nombres connus. Justification : X est inférieur au plus faible sens de la validation croisée (0,556) ; Y = 0,15 est la marge d'infaisabilité et reste inférieure à l'écart observé dans les deux sens (0,176 et 0,278). Si moins de 10 nombres connus : « non concluant ».
Classes : critère atteint → « gloses prédites : table partiellement validée » ; non atteint → « non concluant » (jamais « infirmée » : table peu apprise). « Infaisable » ne s'applique pas (validation croisée > témoin + 0,15).

## Contrôles
200 témoins : mêmes tables avec valeurs permutées entre nombres (mots entre clés-mots, lettres entre clés-lettres), random.Random(20261221), même notation sur la même portion.

## Mesure unique
Un seul run de mesure.py (hache des fichiers P112 d'origine vérifié dans le script) ; sortie brute conservée dans sortie/mesure_P112_brut.txt ; aucun ajustement de table, de normalisation ou de critère après. Les échecs sont rapportés.

## Entrées gelées
Voir SHA256SUMS (inputs/, lib.py, apprendre.py, mesure.py, sortie/table_apprise.json, sortie/apprentissage_CV.txt).
