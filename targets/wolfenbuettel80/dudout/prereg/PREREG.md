# PREREG — HAB Cod. Guelf. 80.4 Aug. 8° (cat. Bourdeau 3897 + vues hors catalogue) — 02/12/2026
Gel AVANT toute mesure ; mesure UNIQUE ; manifeste horodaté RFC 3161 (freetsa) avant exécution.

## Antériorité (voir HANDOFF.md)
Cible Bourdeau `targets/wolfenbuettel80` (main c2af19c543) : clé reconstruite (Codex, 22–26/11) sur f. 103v, lue en partie ; déjà appliquée à
00030, 00036, 00074, 00155 (3 groupes), 00218–00221. Aucune PR ouverte sur la cote (gh, 26 PR ouvertes vérifiées), aucune réservation de contributeur.

## Deux clés gelées, aucune construite par nous
- KA = « clé d'archive », alphabet de f. 104r (vue 00219, main plus tardive), transcrite le 02/12 (prereg/CLE-KA-archive-219.tsv).
- KD = clé Bourdeau, key.tsv tel quel (20 signes, supported + proposed) (prereg/CLE-KD-bourdeau-737f346947.tsv).
Hypothèse principale (consigne) : KA. KD mesurée dans la même exécution, à titre de test indépendant sur pages neuves.

## Transcription
transcription/AVEUGLE-A.tsv (sha256 fc8f5fed…), un sous-agent qui n'a vu ni 00219 ni 00220 ni les notes Bourdeau ; étiquettes de forme de Bourdeau (GUIDE-ETIQUETTES.md),
étalonnées sur la seule transcription en étiquettes de 103v. Une seule passe (écart : pas de passe B).

## Portion réservée
Tous les groupes chiffrés de AVEUGLE-A sauf : vue 00074 (lue par Bourdeau, « uitriolum ») et les 3 groupes de 00155 cités par Bourdeau (OVB34L, OV6, 4LLTF2E).
Soit 00060, 00116, 00155 (reste), 00159, 00161, 00164, 00203, 00205. Exclus : mots clairs, groupes d'un seul signe ou de < 2 signes connus de la transcription, symboles isolés.
Alternative [a/b] → première lecture du transcripteur ; {forme}, ?, # → signe inconnu (groupe compté faux). Aucun groupe de la réserve n'a été déchiffré avant la mesure.

## Métrique (adaptée aux mots courts)
Groupe lu (toutes ses lettres comptées) si son déchiffrement (v=u, j=y=i) est : mot de ≤ 3 lettres dans la liste fermée (scripts/courts.txt + mots courts de alchimie.txt) ;
ou, ≥ 4 lettres : mot des lexiques la/de du dépôt Bourdeau (fréquence ≥ 3) ou de scripts/alchimie.txt, ou préfixe ≥ 4 d'un tel mot (abréviation),
ou (≥ 5 lettres) à distance d'édition ≤ 1 (index de suppressions, approximation), ou deux mots ≥ 3 lettres accolés. Accord = lettres lues / signes de la réserve.
Témoins : 200 clés = permutations des valeurs de la clé entre ses signes (graine 3897), même transcription et lexique.
Étalonnage (portion de clé, transcription Bourdeau de 103v/104v/105r/00030/00036/00074, 157 signes) : KD 0,975, témoins max 0,433 ; KA 0,000.
## CRITÈRE (par clé)
accord(réserve) ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots non décisif. Après la mesure, réserve grillée ; aucun changement rétroactif.
Biais déclarés : alchimie.txt contient des mots déjà lus par Bourdeau (portion de clé) et des mots clairs des pages (Barnas, lumen, sapientia).
