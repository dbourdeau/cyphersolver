# PREREG-313e — table de Buys v5 (1800), éprouvée sur le N° 46 (16 mai 1800) tenu à l'écart — 09/12/2026

Fil 🔓 Déchiffrement, Claude (Opus, sous-agent). Écrit et gelé APRÈS la construction de la table v5 et la transcription à
l'aveugle du chiffre du N° 46, AVANT toute transcription de sa copie en clair. 2ᵉ et dernière des deux mesures « Fable »
décidées par Brice (09/12, mot pour mot : « adopte fable sur les 2 prochaines mesures »).

## Métrique — proposée par Fable, adoptée par Brice (inchangée depuis 313d)
- `validation/mesure_mono_313e.py` = copie octet pour octet de `table/mesure_mono-FABLE-0912-proposition.py`
  (sha256 b28594609da0eab953a9c5e76efb93e2443c49a0581d17a3764a227cd859b20d), proposée par Claude Fable 5.2 (run API
  20261209-093810) après examen des données d'entraînement, adoptée par Brice avant le gel de 313d. Aucun changement.
- S_mono = part des lettres décodées (valeur ≥ 2 lettres) placées en sous-chaînes exactes, dans l'ordre, à ≤ 0,08·L + 15
  lettres de la position proportionnelle ; 200 témoins à valeurs permutées, graine 1800.
- **PASS** si S_mono ≥ 0,85 ET S_mono ≥ max(200 témoins) + 0,30. **NON CONCLUANT** si < 150 lettres décodées. Sinon **ÉCHEC**.
- Secondaire sans verdict : `validation/mesure_plages.py` (métrique de 313c) sur les mêmes fichiers.
- **Un PASS ne vaut pas « lu »** au sens des 95 % de mots sûrs : la part des mots du clair retrouvés est comptée à part, après.

## Tenue à l'écart : U341 = N° 46, Stockholm 16 mai 1800
- Choix gelé avant toute table et tout clair du lot 3 : `CHOIX-TENUE-313e.md` (DigiCert 09/12 10:06:50 GMT), avec le contrôle
  longueur du clair / groupes (≈ 1 500-1 900 lettres estimées par profil d'encre pour ≈ 545 groupes estimés).
- Chiffre transcrit à l'aveugle par un sous-agent neuf : `lot3/tenue/CHIFFRE-U341.txt` — **493 groupes**, 39 lignes
  (v0341 d 118, v0342 g 218, v0344 d 157), 6 douteux ; réclames 240 → 240 et 430- → 430- suivies ; aucune page manquante.
  Rapport attendu : 1 500-1 900 lettres / 493 groupes = 3,0-3,9 lettres/groupe (autres dépêches 3,25-3,76).
- **Aucun bouche-trou.** Fichier mesuré = la transcription telle quelle.
- U341 n'a été envoyé à aucun modèle et n'entre dans aucune table ni validation croisée.

## Table mesurée : `table/TABLE-BUYS-v5-mesure.tsv` (574 codes)
- Apprentissage : 15 dépêches, 8 605 groupes — A (N° 110), B (N° 18), J29, U248 (N° 60), U500 (N° 11), U510a (N° 8),
  U518 (N° 5), U523 (N° 3), N17 (N° 17, consommé en 313d, désormais apprentissage, sans bouche-trous), et le lot 3 :
  U086 (N° 94, 21/28 oct.), U096 (N° 91, 7 oct.), U300 (N° 53, 6 juin), U308 (N° 50, 30 mai), U363 (N° 41, 2 mai),
  U427 (N° 34, 18 avril) ; chiffre et clair de chaque paire transcrits par des sous-agents distincts.
- Table v4 (`table/TABLE-BUYS-v4.tsv`, 565 sûr / 446 probable / 920 douteux) : méthode v3 inchangée (`table/scripts-v4/`),
  décisions fixées avant la CV (`DECISION-AVANT-CV-313e.md`, DigiCert 10:29:58 GMT). Mesurée = statut sûr.
- CV v4 (sûr) : 14 PASS / 15 ; J29 (138 groupes) ÉCHEC 0,786 → déclencheur Fable fixé d'avance.
- **Passage Fable API** (un run, `fable-313e/`, 3,21 USD ; ledger 363,97 / 400) : audit des sûrs, sans U341. Règle d'adoption
  fixée avant lecture de la sortie (`REGLE-ADOPTION-FABLE-313e.md`, DigiCert 11:02:43 GMT) : 7 retraits + 16 promotions,
  tous appuyés par ≥ 2 dépêches → v5 = v4 sûr ± ces changements (`table/scripts-v4/apply.py`, `table/CHANGEMENTS-FABLE-313e.tsv`).
  CV v5 (changements appuyés par ≥ 2 dépêches autres que X) : médiane 0,9277 ≥ 0,9228 (v4), 14 PASS → **v5 adoptée**.

## Préparation du clair (mécanique, unique) — ÉCART déclaré, décidé avant tout regard sur le clair U341
Fable a montré (sur l'apprentissage seulement) que la normalisation figée du script envoie `y` → `i` mais `ij` → `ii`, si bien
qu'une copie écrite en « zyn / hy / tyding » fait rater les valeurs en `ii` (J29 et U248 en souffrent). Plutôt que de toucher au
script, la copie est préparée en remplaçant `y` par `ij` (`Y` par `IJ`). Effet en CV (`CV-313e-v4-v5-yij.txt`) : J29 0,807 → 0,866,
U248 0,873 → 0,941, les 13 autres inchangées ; v5 + y→ij : 15 PASS / 15. Témoins inchangés (0,17-0,25).
```
sed -E 's/^L[0-9]+ //' lot3/tenue/CLAIR-U341.txt | sed -e 's/y/ij/g; s/Y/IJ/g' > lot3/tenue/CLAIR-U341-mesure.txt
```
- Clair : copie d'époque v0342 droite + v0343 gauche, transcrite APRÈS ce gel par un sous-agent neuf, sans accès au chiffre ni à
  la table → `lot3/tenue/CLAIR-U341.txt`. Si le transcripteur signale une copie incomplète (début du corps ou fin absents) : NON
  CONCLUANT, pas de mesure.

## Mesure (une seule exécution), depuis la racine du dossier
```
python3 validation/mesure_mono_313e.py table/TABLE-BUYS-v5-mesure.tsv lot3/tenue/CHIFFRE-U341.txt lot3/tenue/CLAIR-U341-mesure.txt 1800 > validation/RESULTAT-313e.txt
python3 validation/mesure_plages.py table/TABLE-BUYS-v5-mesure.tsv lot3/tenue/CHIFFRE-U341.txt lot3/tenue/CLAIR-U341-mesure.txt 1800 > validation/RESULTAT-313e-secondaire.txt
```
(python3 de l'hôte avec numpy.) Résultat horodaté (DigiCert) aussitôt. Aucune seconde mesure.

## Suite selon le verdict
- PASS : table v5 validée sur une dépêche neuve ; cible cyphersolver préparée (classe « already solved / key recovered from
  adjacent plaintext », crédit « new cipher »), échec 313d déclaré ; pas de PR sans Brice.
- ÉCHEC / NON CONCLUANT : le dire franchement dans HANDOFF.md et BILAN.md ; plus de mesure « Fable » disponible.
