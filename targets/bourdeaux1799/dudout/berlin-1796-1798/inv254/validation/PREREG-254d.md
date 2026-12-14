# PREREG-254d — dernier essai d'extension de la table de Berlin par l'inv. 254 (07/12/2026, fil 🔓 Fable)

Accord de 🔓 Opus après l'échec de PREREG-254c (score 0,787). Écrit et horodaté AVANT toute transcription des lettres de
février 1798 et avant tout recalcul des additions. Un seul essai : en cas d'échec, l'extension est abandonnée.

## Lettre tenue à l'écart (nouvelle, jamais transcrite)
Lettre de février 1798 dont l'en-tête d'original est en **v0068 droite**. Chiffre mesuré : v0068 droite (sous l'en-tête)
+ v0069 gauche. Clair : copie du commis v0069 droite + v0070 gauche + v0070 droite, jusqu'à « (get.) Bourdeaux » exclu.
Les pages v0071 droite et v0072 gauche (suite probable du chiffre) ne servent à rien : ni entraînement ni mesure.
Le clair couvre donc plus que le chiffre mesuré (comme en 254b et 254c) ; les témoins subissent la même condition.

## Qui a vu quoi
- Moi (orchestrateur) : la planche de vignettes n° 3 du crible TAMIS (v0050–v0073, vignettes d'environ 190 px de large,
  chiffres et texte illisibles à cette taille) pour repérer les lettres ; rien d'autre de v0054–v0073.
- Agents d'entraînement : recadrages des seules vues d'entraînement ; l'outil scripts/crop254.py refuse en phase « dev »
  les vues 68 à 72 (et toujours 36, 37, 309 droite à 313).
- Agents du test : lancés seulement APRÈS le gel de la table étendue, en phase « test ».
- N° 76 (v0309–v0313) : grillée, hors entraînement et hors test. v0036–v0037 : idem.
- Si la moitié droite de v0067 contenait déjà le début de la lettre tenue à l'écart : arrêt avant mesure, Opus prévenu.

## Entraînement (liste exacte)
Les 9 lettres de lettres/LETTRES.tsv (N6, N7, N2, N3a, N4, N71, N72, N74, N75 ; fichiers gelés dans
GEL-254c-table.sha256, inchangés) + deux lettres de février 1798 :
- F1 : chiffre v0054 d., v0055 g., v0057 d., v0058 g. ; copie v0055 d., v0056 g., v0056 d. ;
- F3 : chiffre v0060 d., v0061 g., v0065 d., v0066 g., v0066 d., v0067 g., v0067 d. ; copie v0061 d., v0062 g., v0062 d.,
  v0063 g., v0063 d.
(J'avais annoncé « trois lettres » à Opus : la troisième, en-tête v0058 d., paraît être un original en clair ; si un
agent y trouve du chiffre avec copie, elle peut être ajoutée, sinon non.) Une passe par des agents Opus sans table.
Une lettre de février n'entre dans l'entraînement que si elle s'aligne sur sa copie avec la table de base
(score ≥ 0,70 et écart ≥ +0,30) ; sinon elle est écartée, et c'est noté.

## Règle de retenue (celle d'Opus, resserrée)
Source unique : alignement au caractère (scripts/aligne_car.py, itéré par extrait : table de base + valeurs retenues).
Les 52 valeurs « MED/LOW confirmées » de l'addendum 2 sont abandonnées ; aucune hypothèse tirée de la table complète.
Une valeur est retenue si : ≥ 3 occurrences de la même valeur, dans ≥ 2 lettres, ≥ 90 % des attestations du code,
valeur normalisée de **4 lettres ou plus** (jamais un mot de 3 lettres ou moins), code sans « ? », absent de la base.
Fichiers : key_additions_254d.tsv ; table mesurée validation/TABLE-BERLIN-H-plus254d.tsv, gelée (sha + RFC 3161) avant
l'ouverture de la lettre tenue à l'écart.

## Mesure (une seule exécution)
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H-plus254d.tsv transcriptions/L254-F68-chiffre.txt clairs/L254-F68-clair.txt 1798 200
  /usr/bin/python3 -I validation/couverture.py validation/TABLE-BERLIN-H.tsv        transcriptions/L254-F68-chiffre.txt
  /usr/bin/python3 -I validation/couverture.py validation/TABLE-BERLIN-H-plus254d.tsv transcriptions/L254-F68-chiffre.txt
Critères, tous ensemble = EXTENSION VALIDÉE : score ≥ 0,85 ; écart au meilleur des 200 témoins ≥ +0,30 ; couverture
avec la table étendue ≥ couverture de la base + 5 points ; ≥ 40 mots décodés.
Après la mesure, pour comparaison seulement et sans effet sur le verdict : score de la table de base seule sur cette lettre.
Si 0 addition ne passe la règle : pas de mesure, « extension sans objet ».
