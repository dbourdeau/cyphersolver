# PREREG-313d — table de Buys v3 (1800), éprouvée sur le N° 17 tenu à l'écart — 09/12/2026

Fil 🔓 Déchiffrement, Claude (Opus, sous-agent). Écrit et gelé APRÈS la construction de la table v3 et la transcription
à l'aveugle du chiffre du N° 17, AVANT toute transcription du clair du N° 17.

## Métrique — proposée par Fable, adoptée par Brice
- Métrique `validation/mesure_mono_313d.py` = copie octet pour octet de `table/mesure_mono-FABLE-0912-proposition.py`
  (sha256 b28594609da0eab953a9c5e76efb93e2443c49a0581d17a3764a227cd859b20d), **proposée par Claude Fable 5.2 (run API
  20261209-093810) après examen des données d'entraînement (N° 18, N° 110), adoptée par Brice avant le gel**
  (décision du 09/12, mot pour mot : « adopte fable sur les 2 prochaines mesures » ; c'est la 1re des 2). Aucun changement :
  aucun bug manifeste trouvé à la relecture.
- S_mono = part des lettres décodées (groupes de la table mesurée, valeur ≥ 2 lettres) placées dans le clair en sous-chaînes
  exactes, dans l'ordre, à ≤ 0,08·L + 15 lettres de la position proportionnelle ; 200 témoins à valeurs permutées, graine 1800.
- **PASS** si S_mono ≥ 0,85 ET S_mono ≥ max(200 témoins) + 0,30. **NON CONCLUANT** si < 150 lettres décodées. Sinon **ÉCHEC**.
- Rapporté en secondaire, sans verdict : `validation/mesure_plages.py` (métrique de 313c) sur les mêmes fichiers.
- **Un PASS ne vaut pas « lu »** (règle des 95 % de mots sûrs) : la proportion de mots du clair retrouvés par la table est
  comptée à part, après la mesure, sans verdict.

## Apprentissage (seule matière de la table v3)
A (N° 110) et B (N° 18, chiffre corrigé de 3 groupes après relecture à l'image : `lot2/chiffre/CHIFFRE-B-corrige-0912.txt`,
détail `lot2/notes/RELECTURE-DOUTES.tsv`), et six nouvelles paires du lot 2, chiffre et clair transcrits par des
sous-agents distincts : J29 (29 juillet 1800, 138 gr.), U248 (N° 60, 27 juin 1800, 719), U500 (N° 11, 31 janv. 1800, 509),
U510a (N° 8, janv. 1800, 645), U518 (N° 5, 17 janv. 1800, 329), U523 (N° 3, 10 janv. 1800, 401). Total 4 208 groupes.
Alignement : scripts de Fable (`table/scripts-v3/`, configuration 5 « retenue pour la v2 » : contrainte de tranche par marque,
coupe syllabique, départ table v2, 12 itérations) + alignement indépendant de zéro ; statut déclassé si les deux divergent.

## Table mesurée
- `table/TABLE-BUYS-v3.tsv` (1 418 codes : 323 sûr, 286 probable, 809 douteux).
- Table mesurée = **statut `sûr` seul** : `table/TABLE-BUYS-v3-mesure.tsv` (323 codes).
- Choix fait sur validation croisée « une dépêche laissée de côté » (`validation/CV-313d.txt`) après essai de 4 sous-tables sur
  les 6 mêmes blocs (chemins multiples, déclaré) : sûr seul = 5 PASS sur 5 blocs concluants (S_mono 0,853 à 0,952, témoins max
  0,27-0,29) ; sûr+probable = 3 PASS / 5. Le N° 17 n'a servi à aucun de ces choix.

## Tenue à l'écart (une seule unité) : N° 17, Stockholm 18 février 1800
- Choix gelé avant (`validation/CHOIX-TENUE-313d.md`, DigiCert 09/12 09:27:10 GMT) : le 29 juillet (≈ 138 groupes) n'atteint
  pas 250 groupes → N° 17. Réserve : même semaine que B.
- Chiffre transcrit à l'aveugle par un sous-agent neuf (`lot2/tenue/CHIFFRE-N17.txt`, 524 groupes, 21 douteux).
- **Écarts connus avant la mesure** : (1) une page de chiffre manque entre v0483 et v0485 (réclame 110° non suivie ;
  v0484 droite et v0485 gauche blanches, vérifié) ; (2) les fins de lignes de v0482 (L01-L08) sont coupées à x = 4600
  (passe complémentaire refusée par le contrôle de permissions ; 8 groupes « … », sans doute 0 à 1 groupe perdu par ligne).
- Fichier mesuré : `lot2/tenue/CHIFFRE-N17-mesure.txt` = transcription + **196 bouche-trous `000`** à l'endroit de la page
  manquante (moyenne des pages pleines 198 et 195), pour garder la position proportionnelle. Simulation sur U510a
  (page retirée) : sans bouche-trous 0,59 ÉCHEC, avec 0,93 PASS (CV-313d.txt). Ce choix est fixé ici, avant le clair.
- Clair : copie d'époque sur v0483 droite + v0484 gauche, transcrite APRÈS le gel par un autre sous-agent neuf, sans accès
  au chiffre ni à la table → `lot2/tenue/CLAIR-N17.txt`. Préparation mécanique unique :
  `sed -E 's/^L[0-9]+ //' lot2/tenue/CLAIR-N17.txt > lot2/tenue/CLAIR-N17-mesure.txt`.
  Si le transcripteur signale une copie incomplète (début du corps ou souscription absents), pas de mesure : NON CONCLUANT.

## Mesure (une seule exécution)
`python3 validation/mesure_mono_313d.py table/TABLE-BUYS-v3-mesure.tsv lot2/tenue/CHIFFRE-N17-mesure.txt lot2/tenue/CLAIR-N17-mesure.txt 1800 > validation/RESULTAT-313d.txt`
(python3 de l'hôte avec numpy, lancé depuis la racine du dossier ; `/usr/bin/python3 -I` n'a pas numpy.)
Puis, en secondaire : `python3 validation/mesure_plages.py table/TABLE-BUYS-v3-mesure.tsv lot2/tenue/CHIFFRE-N17-mesure.txt lot2/tenue/CLAIR-N17-mesure.txt 1800 >> validation/RESULTAT-313d-secondaire.txt`.
Résultat horodaté (DigiCert) aussitôt. Aucune seconde mesure sous ce pré-enregistrement.

## Suite selon le verdict
- PASS : table v3 validée pour le système de Buys 1800 (crédit « new cipher » : le texte vient des copies d'époque) ;
  préparer une cible cyphersolver (pas de PR sans Brice). Lecture des pièces sans copie (N° 26 v0450 d) = autre PREREG.
- ÉCHEC / NON CONCLUANT : le dire dans HANDOFF.md ; il reste 1 mesure sous la décision de Brice.
