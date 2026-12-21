# PREREG-K3 : TROISIÈME mesure, page 34 feuillet gauche (pièce K, « Douplet » du 28 nov./8 déc. 1712)

Rédigé et haché par le fil 🔓 le 21/12/2026, AVANT toute lecture de signes de cette page, avec l'accord de ✉️ (« réplication après une réussite, pas une nouvelle tentative après un échec »).

## Statut déclaré : TROISIÈME MESURE (réplication)
Historique des mesures sur cette cible, tel que connu au moment de l'écrire :
1. Pièce I (étalonnage, un lecteur) : S = 0,7267, rang 1/201 (PREREG-I).
2. Pièce N, page 52 : ÉCHEC, critère non atteint : lecteur A S = 0,4592, lecteur B S = 0,5541 (PREREG-N).
3. Pièce K, page 33 feuillet droit : 2e tentative déclarée après l'échec de la page 52 : critère ATTEINT : A S = 0,7975, B S = 0,8678, meilleur témoin 0,2810 / 0,2789 (PREREG-K2, avenant n° 1).
La présente mesure est la 3e sur les pages tenues à l'écart (pièces I, N, K). Elle ne remplace ni n'efface aucun résultat précédent. Un échec ici serait publié avec les autres.

## Portion
Page 34 du PDF Riksarkivet (Pommeranica vol. 149, Meyerfeldt 1713, pièce K), FEUILLET GAUCHE : suite directe du chiffré de la page 33d, ≈ 14-15 lignes d'encre foncée, ≈ 450-500 signes. Aucun en-tête. Recadrage 300 dpi, comme la page 33d.

## Clair, clé, outil : inchangés
- Clair : `clair_K.txt` (sha256 2b6219a4fc0e5054b810a2793e319dbdaf0cfdf74fead5ac5d7bba29aa408c70), transcrit pour la mesure K2, REPRIS tel quel sans aucune modification. Déclaré : le clair a été lu et transcrit pour K2 ; il n'est pas retranscrit. Les lecteurs de signes ne le voient pas.
- Clé gelée key.tsv (sha256 756b750d2d489d6d59ad9035966d23a7b22f4e6654af4b02985a6854b5947e00) : AUCUNE correction (l'hypothèse « RS = t ? » vue en descriptif à la page 33 n'est pas appliquée).
- Outil mesure_I.py (sha256 d73c9d45125f2f9ebe71f2480c5d8cf36e1037c1c9573d7c5185191d9b2914a4), inchangé, mêmes règles de décodage, de normalisation, d'alignement semi-global, mêmes 200 tables permutées et 200 chaînes mélangées.
- Règle des BS : AVENANT-K2-1 (sha256 0785f605967f9e9fbbd1bfe1a0b55a746e5305f713b00ba8d9cf01284c219ad2) appliqué IDENTIQUEMENT : BS conservés tels que lus ; jeton `|` seul retiré par le sed déclaré ; autres lectures des BS = descriptif post hoc seulement.

## Critère (inchangé)
Pour CHAQUE lecteur (A et B) : S ≥ 0,65 ET S ≥ (meilleur des 200 tables permutées et des 200 chaînes mélangées) + 0,30.

## Faisabilité
Le critère est atteignable : mêmes clé, outil et main que la page 33d où il a été atteint (0,80 et 0,87 contre des témoins à 0,28). Aucune raison de supposer le contraire ; risque déclaré : le chiffré de la page 34g peut contenir un passage non couvert par le clair retenu (nombres, nulles) ; il serait alors compté tel quel, sans retouche.

## Ordre
1. Deux NOUVEAUX lecteurs aveugles (sans clé, valeurs, clair, ni lecture des autres pages ni des mesures précédentes) transcrivent à partir du recadrage 300 dpi, comme à K2 (A de haut en bas, deux passes ; B de bas en haut puis de haut en bas). 2. Gel (SHA-256 bruts et prétraités, de ce PREREG, de l'avenant, du clair, de l'outil, de la clé) avant que quiconque lise la suite du clair pour cette page. 3. Un agent vérifie les sommes puis fait UNE seule mesure par lecteur. 4. Verdict par lecteur ; toute autre analyse est descriptive, post hoc. 5. En cas d'échec technique matériel (entrée mal formée) : correction du seul format, jamais de l'outil, de la clé ni des lectures, consignée.
