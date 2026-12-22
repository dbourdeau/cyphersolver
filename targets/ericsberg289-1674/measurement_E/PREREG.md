# PREREG — la table v2 apprise sur les lettres du 21/10, du 30/10 et du 18/11/1674 prédit-elle les gloses de la pièce E (2/12/1674, image 135) ?
Ericsbergsarkivet vol. 289 (Riksarkivet, A0040370), lettres chiffrées de Karl XI à Bengt Oxenstierna.
Rédigé le 2026-12-21 vers 14:39Z (UTC), AVANT tout chargement des gloses de lecture-E/ (ordre : LOG.md).

## Nature de la mesure
FAIT : les gloses sont des annotations d'époque d'une main non identifiée, seule vérité extérieure disponible (aucun clair connu). ANALYSE : une glose n'est pas un clair. La mesure teste la cohérence d'une table nombre → valeur avec une vérité extérieure PARTIELLE et bruitée. Aucune lecture ni aucun déchiffrement n'est revendiqué.

## Divulgation
L'orchestrateur a lu les comptes rendus des lecteurs de E, qui citent des gloses de E (till, Churförsten, exprimera, resolve, armeén, land, i Churbrandenburg…), et le triage 115-136. Ces mots figurent aussi dans la consigne reçue par l'agent de mesure. Ils ne sont pas utilisés pour l'apprentissage : la table v2 est produite par apprendre_cv.py à partir des seuls fichiers d'apprentissage gelés (inputs/lecteur{A,B}_P109…P132.txt), sans saisie manuelle. Constat (FAIT) : la table v2 contient 1009 → « armee », appris sur la pièce D (où 1009/armee figurait déjà dans la divulgation de mesure-D) ; il n'est pas retiré. La pièce D (18/11), grillée pour toute mesure, sert ici seulement à l'apprentissage et comme tour de validation croisée. Aucun fichier interdit n'a été ouvert : colonne [glose] de lecture-E (A et B), NOTES-LECTEUR-*.md de lecture-E, TRIAGE.md, TRIAGE-115-136.md, HANDOFF.md, PR-DEPOT/, FILE-DECHIFFREMENT.md, clone de Daniel, web. Les nombres de E n'ont été lus qu'à travers un filtre sed qui retire glose et remarques (inputs/*_P135_nombres_sans_gloses.txt).

## Modèle et table v2 (lib.py, apprendre_cv.py ; sortie/table_v2.json)
Méthode de mesure-D/lib.py, inchangée : normalisation de glose (casse, ß → ss, diacritiques, w → v, lettres seules) ; glose douteuse (? {} | ()) au poids 0,5 ; valeur d'un nombre = 0, 1, 2-4 lettres ou mot ; EM avant-arrière, 30 itérations, α = 1, prior de longueur FIXE (nul 0,05, 1 lettre 0,70, 2 lettres 0,15, 3 lettres 0,05, queue géométrique ; nombres ≥ 1000 : uniforme 1-40) ; initialisation par les groupes lettre à lettre et d'un seul nombre ; apprentissage sur A et B ; « connu » = valeur majoritaire de compte ≥ 1 et part ≥ 0,5 ; valeur vide = nul prédit (non noté).
Écarts (marqués « ÉCART E » dans lib.py) : (1) retrait du « ( » en tête de jeton, marque d'arc du lecteur A de E (0 cas en apprentissage) ; (2) exclusion des gloses dont le champ dit barré(e), raturé(e) ou illisible, en plus de biffé, points de suspension, tache, guillemets (13 groupes de B en 18/11 désormais exclus ; aucun effet sur 21/10 et 30/10). Contrôle : le tour « 18/11 tenu à l'écart » redonne la table de mesure-D (123 connus dont 18 nuls) et ses accords sur D (A 0,629 ; B 0,592 sans les gloses barrées).
Table v2 (11 pages P109-P132, A+B, 648 groupes glosés dont 276 sûrs et 372 douteux) : **151 nombres connus dont 22 nuls** (83 valeurs d'une lettre, 19 de deux, 7 de trois-quatre, 20 de cinq lettres ou plus). Par rapport à mesure-D : 103 identiques, 7 changées, 41 ajoutées, 13 retirées (liste : sortie/apprentissage_CV.txt).

## Validation croisée « laisser une pièce de côté » (sortie/apprentissage_CV.txt ; portion et notation de E)
| pièce tenue à l'écart | lecteur | connus | accord | témoins permutés max | témoin fréquences |
|---|---|---|---|---|---|
| 21/10 | A | 281 | 0,726 | 0,238 | 0,238 |
| 21/10 | B | 307 | 0,752 | 0,238 | 0,218 |
| 30/10 | A | 196 | 0,673 | 0,224 | 0,260 |
| 30/10 | B | 215 | 0,647 | 0,237 | 0,270 |
| 18/11 | A | 423 | 0,624 | 0,180 | 0,213 |
| 18/11 | B | 382 | 0,589 | 0,181 | 0,220 |
Poolé 1195/1804 = 0,662 ; témoins poolés max 0,174 ; fréquences 0,231 → FAISABLE (0,662 > 0,231 + 0,15). Attache décalée d'un groupe (descriptif) : −1 poolé 0,166, +1 0,172, au niveau des témoins : l'attache de la glose au bon groupe est déterminante.

## Étendue de E et faisabilité (sortie/bornes_E_sans_gloses.txt, sortie/simulation_faisabilite.txt)
Nombres seuls, table v2 : 22 groupes et 72 nombres par lecteur ; A 65 nets, 43 connus non nuls ; B 65 nets, 40 connus. Bornes supérieures (tous les groupes, glosés ou non). Simulation (règle de choix écrite dans LOG.md avant le run) : tirages de groupes des portions de CV jusqu'à 30 connus, 2000 par tour×lecteur : accord réel médiane 0,667 (q05 0,486) ; max des 200 témoins médiane 0,300, q99 0,400 ; faux positif (un témoin permuté pris pour la table) 0/12 000 ; puissance du critère ci-dessous 0,946 (le plus faible : 18/11 B 0,85). → FAISABLE à la taille de E.

## Portion mesurée sur E (règle mécanique)
Pour chaque lecteur R ∈ {A, B}, page P135 seule (P133, P134, P136 sans groupe ; le rabat doublon de P134 est ignoré) : TOUS les groupes de R portant une glose sûre ou douteuse, ni sans glose (« — ») ni exclue (barré, biffé, raturé, illisible, tache, …, guillemets). La glose notée est celle de R ; les nombres sont ceux de R ; un nombre douteux (?, {a|b}) est inconnu (non noté). Aucune exigence d'accord avec l'autre lecteur. Mesure faite deux fois (A puis B) : c'est la réplication.

## Notation (identique à mesure-D, tolérante aux groupes mixtes)
Programmation dynamique : chaque nombre couvre un segment contigu (éventuellement vide) de la glose, dans l'ordre, glose entière couverte ; un nombre connu est CORRECT si son segment est exactement sa valeur prédite ; alignement maximisant les corrects ; segments bornés à 4 lettres pour les nombres < 1000 à valeur courte ou inconnue, sans borne sinon (repli sans borne si aucun alignement borné). Accord = corrects / connus (nuls prédits exclus). Annexe non décisionnelle : notation stricte, détail par type de groupe et par statut de glose.

## Contrôles
(a) 200 témoins : valeurs de la table v2 permutées entre nombres connus non nuls, random.Random(20261221), même portion, même notation. (b) Témoin « fréquences » : chaque connu non nul prédit par la lettre la plus fréquente des gloses d'apprentissage (« a »).

## Critère (fixé ici, d'après la validation croisée et l'étendue de E)
Pour CHAQUE lecteur : **accord ≥ X = 0,50 ET accord ≥ max(meilleur des 200 témoins permutés, témoin fréquences) + Y, Y = 0,15 ET au moins N = 30 nombres connus mesurés.**
Justification : X = 0,50 est sous le plus faible tour×lecteur de la CV (0,589) et au-dessus du q99 du max des témoins à 30 connus (0,400) ; Y = 0,15 comme en mesure-D (écart CV ≈ 0,43) ; N = 30 ≈ 75 % de la plus petite borne de E (40), au lieu des 80 de mesure-D, non atteignables. Choix fait selon la règle écrite dans LOG.md avant la simulation (Y le plus grand, puis X le plus grand, parmi les couples à faux positif ≤ 0,01, P(max témoins ≥ X) ≤ 0,05 et puissance ≥ 0,60).
Classes : critère atteint pour A ET B → « gloses prédites : table partiellement validée » ; atteint pour un seul lecteur ou aucun, ou N non atteint → « non concluant » (réplication manquée si un seul). Jamais « lu », « déchiffré », « infirmé ».

## Sensibilité à l'attache des gloses (DESCRIPTIF, NON DÉCISIF)
Les gloses sont écrites entre deux lignes de chiffres ; B les rattache au groupe du dessous. Le script rapporte aussi, pour chaque lecteur, la mesure avec la glose du groupe g notée sur les nombres du groupe g−1 (arrière) et g+1 (avant), avec leurs témoins, ainsi que la portion « règle D » (nombres confirmés par l'autre lecteur). Aucun de ces chiffres n'entre dans le critère.

## Mesure unique
Un seul run de `python3 -I -B mesure_E.py` : vérifie les hachés de lecture-E/lecteur{A,B}/P135.txt (sortie/sha256_lecture_E.json) et l'identité des nombres avec la copie gelée sans glose ; écrit sortie/mesure_E_brut.txt en mode exclusif (un second run échoue). Aucun ajustement de table, de normalisation, de notation, de portion ou de critère après le run ; écarts rapportés tels quels.

## Entrées gelées
SHA256SUMS : inputs/ (22 lectures d'apprentissage, 2 fichiers de nombres de E sans glose), lib.py, apprendre_cv.py, bornes_E_sans_gloses.py, simulation_faisabilite.py, mesure_E.py, sortie/table_v2.json, sortie/apprentissage_CV.txt, sortie/cv_groupes.json, sortie/bornes_E_sans_gloses.txt, sortie/bornes_E_sans_gloses.json, sortie/simulation_faisabilite.txt, sortie/critere.json, sortie/sha256_lecture_E.json.
