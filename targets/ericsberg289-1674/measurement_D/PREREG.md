# PREREG — une table nombre → valeur apprise sur les lettres du 21/10 et du 30/10/1674 prédit-elle les gloses de la pièce D (18/11/1674) ?
Ericsbergsarkivet vol. 289 (Riksarkivet, A0040370), lettres chiffrées de Karl XI à Bengt Oxenstierna.
Rédigé le 2026-12-21 vers 13:59Z (UTC), AVANT tout chargement des gloses de lecture-D/ (voir LOG.md pour l'ordre).

## Nature de la mesure
FAIT : les gloses sont des annotations d'époque d'une main non identifiée. ANALYSE : une glose n'est pas un clair. La mesure teste la cohérence d'une table avec une vérité extérieure PARTIELLE et bruitée (gloses lues par deux lecteurs aveugles, dont près de la moitié marquées douteuses). Aucune lecture ni aucun déchiffrement n'est revendiqué.

## Divulgation
L'orchestrateur a lu des comptes rendus des lecteurs de D citant quelques gloses (armee/1009, resolution/2998, Churfürsten/1289, eftrasa?, Gallica, Flattera, Fortuna…) et les a notées dans un journal que l'agent de mesure ne lit pas. Ces mots figurent dans la consigne reçue par l'agent ; ils n'entrent pas dans l'apprentissage : la table est produite par apprendre_cv.py à partir des seuls fichiers d'apprentissage gelés (inputs/), sans saisie manuelle. (Constat : la table contient 1289 → « efterforst » et pas 1009 ; 2998 n'y est pas retenu.) Aucun fichier interdit n'a été ouvert (TRIAGE*, HANDOFF, NOTES de lecture-D, FILE-DECHIFFREMENT, clone cyphersolver, web).

## Leçons tirées de mesure-gloses-P112 (non concluant, 4 groupes mesurés)
Le filtre « A et B d'accord sur la glose ET la découpe » laissait 4 groupes sur 28 ; la notation stricte comptait faux tout groupe mixte. Ici : (1) la portion ne demande PAS l'accord des gloses ni des découpes ; (2) la notation tolère les groupes mixtes ; (3) l'apprentissage utilise tous les groupes glosés, gloses douteuses comprises (poids 0,5).

## Modèle (lib.py, apprendre_cv.py ; table : sortie/table_apprise.json)
- Normalisation de la glose : casse ignorée, ß → ss, diacritiques retirés (å, ä → a ; ö → o), w → v, fragments « + » concaténés, {a|b} → a, lettres seules gardées. Glose douteuse = contient ?, {}, |, ou () ; exclue si « biffé », « … », « tache » ou guillemets ; « — » = sans glose.
- Valeur d'un nombre = chaîne de 0 (nul), 1 (lettre), 2-4 (syllabe) ou plus (mot du nomenclateur) lettres. Alignement monotone et contigu du groupe sur sa glose ; EM avant-arrière, 30 itérations ; P(v|n) = (compte attendu + α·P0(v)) / (total + α), α = 1 ; P0(v) = q(longueur) × produit des fréquences de lettres ; q FIXE : nul 0,05, 1 lettre 0,70, 2 lettres 0,15, 3 lettres 0,05, queue géométrique ; nombres ≥ 1000 : q uniforme sur 1-40 lettres. Initialisation par les groupes lettre à lettre et d'un seul nombre. Apprentissage sur les DEUX lecteurs (chaque lecteur est un item), glose sûre poids 1, douteuse 0,5.
- Nombre « connu » : valeur majoritaire de compte attendu ≥ 1 et de part ≥ 0,5. Valeur vide = nul prédit (non noté, compté à part).
- Version v1 (prior de longueur appris) écartée avant D après diagnostic (32 tiré vers le nul) ; ses chiffres sont dans LOG.md. Aucune autre variante essayée.
- Table finale (6 pages, A+B : 337 groupes glosés) : 123 nombres connus dont 18 nuls ; 73 valeurs d'une lettre, 11 de deux, 3 de trois, 2 de quatre, 16 de cinq lettres ou plus (mots ou fragments du nomenclateur) (ex. 777 alliance, 1281 efter, 1495 den, 1636 engagement).

## Validation croisée (sortie/apprentissage_CV.txt, même portion et même notation que pour D)
| sens | lecteur | connus | accord | témoins permutés max | témoin fréquences |
|---|---|---|---|---|---|
| 21/10 → 30/10 | A | 182 | 0,670 | 0,225 | 0,275 |
| 21/10 → 30/10 | B | 197 | 0,650 | 0,223 | 0,279 |
| 30/10 → 21/10 | A | 196 | 0,735 | 0,255 | 0,255 |
| 30/10 → 21/10 | B | 209 | 0,727 | 0,258 | 0,249 |
Poolé 546/784 = 0,696 ; 200 témoins poolés : max 0,204 ; fréquences 0,264. 0,696 > 0,264 + 0,15 → mesure FAISABLE. Par type : lettre à lettre 0,80-0,91, mixtes 0,58-0,70, mots isolés 1/5 connus corrects (trop peu pour conclure). Gloses sûres 0,80-0,85, douteuses 0,54-0,64.

## Portion mesurée sur D (règle mécanique)
Pour chaque lecteur R ∈ {A, B} et chaque page P128-P132 : tous les groupes de R portant une glose (sûre ou douteuse, non exclue) dont TOUS les nombres sont nets (chiffres seuls) et figurent à l'identique, contigus, dans le flux de nombres de l'autre lecteur (alignement difflib des flux de la page, comme consensus-D). La glose notée est celle de R. La mesure est faite deux fois (A puis B) : c'est la réplication. Borne sans gloses (sortie/bornes_D_sans_gloses.txt) : A 188 groupes / 427 nombres connus ; B 192 / 428 (avant filtre « glose présente »). Les 19 positions en désaccord de consensus-D sont exclues d'office.

## Notation (tolérante aux groupes mixtes)
Programmation dynamique : chaque nombre du groupe couvre un segment contigu (éventuellement vide) de la glose, dans l'ordre, la glose entière étant couverte. Un nombre connu est CORRECT si son segment est exactement sa valeur prédite ; on retient l'alignement qui maximise le nombre de corrects. Segment d'un nombre < 1000 dont la valeur fait ≤ 4 lettres (ou inconnu) : 0 à 4 lettres ; nombres ≥ 1000 ou valeurs longues : sans borne ; si aucun alignement borné n'existe, sans borne pour tous. Accord = corrects / connus (nuls prédits exclus). Couverture = connus / nombres. Rapport annexe non décisionnel : notation stricte, détail par type de groupe et par statut de glose.

## Contrôles
(a) 200 témoins : valeurs de la table permutées entre nombres connus non nuls (mêmes nombres connus, même couverture), random.Random(20261221), même portion, même notation. (b) Témoin « fréquences » : chaque nombre connu non nul prédit par la lettre la plus fréquente des gloses d'apprentissage (« a »).

## Critère (fixé ici, d'après la validation croisée)
Pour CHAQUE lecteur : accord ≥ X = 0,50 ET accord ≥ max(meilleur des 200 témoins permutés, témoin fréquences) + Y, Y = 0,15 ET au moins N = 80 nombres connus mesurés.
Justification : X = 0,50 est 0,15 sous le plus faible sens×lecteur de la CV (0,650), pour absorber un changement de lettre (D est postérieure de trois semaines, autre contenu) ; Y = 0,15 est le seuil d'infaisabilité, bien inférieur à l'écart observé en CV (≈ 0,40) ; N = 80 est moins de la moitié des connus par lecteur en CV (182-209) et moins du cinquième de la borne D (427).
Classes : critère atteint pour A ET B → « gloses prédites : table partiellement validée » ; atteint pour un seul lecteur ou aucun, ou N non atteint → « non concluant » (réplication manquée si un seul). Jamais « lu », « déchiffré », « infirmé ».

## Mesure unique
Un seul run de `python3 -I -B mesure_D.py` : vérifie les hachés des 10 fichiers lecture-D (sortie/sha256_lecture_D.json), écrit sortie/mesure_D_brut.txt en mode exclusif (un second run échoue). Aucun ajustement de table, de normalisation, de notation ou de critère après le run ; échecs rapportés tels quels.

## Entrées gelées
SHA256SUMS : inputs/ (lectures d'apprentissage et nombres de D sans gloses), lib.py, apprendre_cv.py, bornes_D_sans_gloses.py, mesure_D.py, sortie/table_apprise.json, sortie/apprentissage_CV.txt, sortie/bornes_D_sans_gloses.txt, sortie/sha256_lecture_D.json.
