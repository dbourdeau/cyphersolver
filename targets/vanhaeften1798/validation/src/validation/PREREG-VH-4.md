# PREREG-VH-4 — table v3 de Van Haeften (Vienne 1798, NA 2.01.08 inv. 241) sur le N° 23 tenu à l'écart — 08/12/2026

Demandé par Brice (« Faire la v3 »). Écrit avant d'ouvrir v0034-v0038 (aucune n'a été ouverte par cette session ; seul le crible les décrit : volet chiffré N° 23 sur v0034 droite (~9 lignes) et v0035 gauche (~11 lignes), clair d'époque en regard sur v0035 droite, fin sur v0038 ; v0036-0037 = doublons des volets). Les N° 26 et 27 ont servi aux tests PREREG-VH-2/3 (échec/non discriminant) : ils ENTRENT désormais dans l'apprentissage et ne comptent plus comme témoins.

## Apprentissage de la v3
N° 29-34 (déjà dans la v2) + N° 26 (`chiffre-n26/`, `clairs-n26/CLAIR-N26-complet.txt`) + N° 27 (`chiffre-n27/` relu, `clairs-n27/CLAIR-N27-complet.txt`). L'agent de table part de la v2 (`table-v2/`) et ne voit AUCUNE donnée du N° 23.
Relecture du N° 27 : l'agent du chiffre avait signalé un 7 à crochet haut confondable avec un 4 (378, 776, 76, 782, 737, 747). Un second agent Sonnet relit tout le chiffre à l'aveugle ; un script liste les désaccords ; un troisième agent tranche chaque désaccord sur l'image seule (deux lectures proposées, sans clair ni table). Fichier retenu : `chiffre-n27/CHIFFRE-N27-v2.txt`. L'original reste intact. La table est construite sur le fichier retenu.

## Unité tenue à l'écart (une seule) : N° 23 (Weenen 3 janv. 1798)
Chiffre : v0034 droite puis v0035 gauche (v0036, v0037 = doublons, pour lever un doute seulement). Clair : v0035 droite et suite (v0038 gauche ou autre, constaté par l'agent). Si le chiffre N° 23 est incomplet ou si le clair en regard n'est pas le sien : dit tel quel, sans mesure ; repli : N° 26 du volume ne peut plus servir ; repli = v0497-0498 (nov. 1798, chiffre v0497 droite + v0498 gauche, clair v0498 droite), décidé ici sur le seul critère « paire inutilisable ». Une seule unité mesurée.
Vues manquantes éventuelles : récolte IIIF `full/max`, 1 requête / 8 s, arrêt au premier 403 ou 429.

## Cloisonnement
Agent chiffre N° 23 et agent clair N° 23 : deux Sonnet distincts, sans table, sans l'autre. Gel (sha256 + DigiCert) du chiffre, du clair, puis de la table v3 AVANT la mesure ; clair non ouvert par la session avant la mesure. Une exécution de `mesure_vh3.py` (gelé le 08/12 12:03:39, inchangé).

## Barres (identiques à PREREG-VH-3, fixées)
Mesure par plages (≥ 5 lettres, tolérance ⌊n/5⌋ éditions), 200 tables permutées.
- NON DISCRIMINANT : q99 ≥ 0,9 ou moins de 8 plages ≥ 5 lettres.
- TABLE VALIDÉE : couverture ≥ 0,40 ET taux ≥ 0,50 ET taux − q99 ≥ 0,25.
- ÉCHEC : taux − q99 < 0,10. Sinon INDÉTERMINÉ.
Repère : N° 27 avec la v2 : 0,30 / q99 0,25 (échec).

## Suite
Validée : décodage des 25 vues sans clair (une transcription gelée, un décodage chacune), lecteur indépendant ne voyant que les chaînes décodées ; « décodé en partie », trous déclarés ; « lu » seulement au-dessus de 95 %. Sinon : bilan et arrêt. Pas de seconde mesure. Pas de PR ni message à Daniel sans mot de Brice ici (une PR « lecture partielle » ne serait possible qu'après validation et lecteur indépendant).
