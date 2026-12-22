# PREREG-K2 : deuxième tentative de validation sur une portion tenue à l'écart (Meyerfeldt 1713, pièce K, page 33)

Écrit le 2026-12-21 par l'orchestrateur (🔓), AVANT toute lecture des signes de cette portion et AVANT toute lecture du clair de la pièce K.

## Statut : DEUXIÈME TENTATIVE
La première tentative (page 52 de la pièce N, mesure-N-page52/RESULTAT-N.md) a échoué : critère non atteint pour les deux lecteurs (A 0,4592 ; B 0,5541 ; critère S ≥ 0,65 ET S ≥ meilleur témoin + 0,30). Cet échec est cité dans tout compte rendu de cette tentative. Il n'est pas effacé. Le critère n'est PAS modifié.
Ce qui change, déclaré : (a) la portion (pièce K, « Douplet » du 28 nov./8 déc. 1712, arrivée le 8 janv. 1713) ; (b) les lecteurs aveugles travaillent sur un recadrage à 300 dpi (≈ 55 px par ligne de manuscrit au lieu de ≈ 30), parce que la lecture des signes était le point faible de la première tentative (accord A/B 53 %) ; (c) les virgules entre groupes de signes, nettement visibles sur cette pièce, sont notées `|` par les lecteurs et retirées par un prétraitement mécanique avant décodage (voir ci-dessous).

## Portion
Page 33, feuillet de droite : ≈ 14 lignes de chiffré (≈ 500 signes), l'en-tête manuscrit (date) exclu. Clair de comparaison : le clair moderne de la lettre K, pages 34 (feuillet de droite) et 35 (texte courant seulement, en-tête, adresse, formules et signature exclus par `%`). La portion est la première moitié du chiffré de K : on s'attend à ce que le décodé s'aligne sur la première partie du clair ; l'alignement est semi-global sur TOUT le clair.

## Critère (inchangé, repris de mesure-I-etalonnage/PREREG-N.md, sha256 0c819fb5816b2116d37d427f4d627afbc1ddcb6df33e7f812203133cee322d29)
Pour CHAQUE lecteur (A et B) : S ≥ 0,65 ET S ≥ (meilleur des 200 tables permutées et des 200 chaînes mélangées) + 0,30.
Mêmes règles de décodage, de normalisation et d'alignement ; outil mesure_I.py inchangé (sha256 d73c9d45125f2f9ebe71f2480c5d8cf36e1037c1c9573d7c5185191d9b2914a4) ; clé gelée key.tsv (sha256 756b750d2d489d6d59ad9035966d23a7b22f4e6654af4b02985a6854b5947e00, issue de cyphersolver origin/main ffc417ae3ad). Aucune correction de la clé n'est permise.

## Prétraitement déclaré
Le jeton `|` seul (coupure de mot notée par le lecteur) est supprimé de la ligne par `sed 's/ | / /g; s/^| //; s/ |$//'` avant décodage ; les fichiers bruts des lecteurs et les fichiers prétraités sont tous deux hachés avant le clair. Aucune autre modification des transcriptions.

## Ordre
1. Les deux lecteurs transcrivent à l'aveugle (sans clé, sans valeurs, sans clair) ; 2. gel (SHA-256 bruts et prétraités) avant que quiconque lise le clair de K ; 3. un agent de mesure vérifie les sommes, lit ensuite le clair, le hache, puis fait UNE mesure par lecteur ; 4. verdict par lecteur ; toute autre mesure est descriptive.
Si ce critère n'est pas atteint, la page 33 est grillée, l'échec s'ajoute au premier et aucune troisième tentative ne se fait sans décision de Brice.
