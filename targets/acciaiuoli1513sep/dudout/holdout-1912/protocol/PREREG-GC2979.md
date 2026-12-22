# PREREG — Ginori Conti 29.79, cc. 1r-2v (lead Bourdeau 11296)
Roberto Acciaiuoli, orateur florentin en France, à Niccolò Capponi, Amiens, 10 sept. 1513.
Écrit le 19/12/2026 AVANT tout téléchargement ou regard sur les images de 29.79 (seule la description de Daniel est connue :
lead 11296 et vetting_2026-12-18_ginori_conti/log.md, « 1v, 2r, 2v about 55 cipher lines, superscript digits, no gloss »).

## Clés candidates (gelées, SHA-256 du fichier tel que copié)
- K1 = `targets/acciaiuoli1513/key.tsv` (PR #841, aaymeloglu ; origin/main 8980a115…, dernier commit du fichier ae02949d…)
  sha256 5fa690db25ead9dbb373d5a225eb4f381514c752219e84afc3d71760a1c8b46d. Seconds valeurs (key-second.tsv, e9dddd79…) NON
  appliquées par le décodeur (comme dans le dépôt).
- K2 = notre clé machiavelli-1510 (VI/82, Dieci → oratori di Francia e Roma), `machiavelli-1510/v134-v125/KEY.tsv`
  sha256 81efd28eb2fa5173c3331b2a687eb4e85f7562d76bab370368c36edd9b36567a.
- K3 = notre CLE_A1 (v6 Pandolfini + A1), `acciaiuoli-amiens-1513/cle/CLE_A1.json` (SHA dans CLE_A1.sha256).

## Transcription
- Tous les signes chiffrés de cc. 1v-2v (et 1r s'il y en a), une ligne du manuscrit par ligne, jetons au format de
  `192-transcription.txt` (forme^exposant, {a/b} douteux, ? non identifié, [del]). Faite AVEC connaissance de K1 (écart :
  pas aveugle, dit). Gelée par SHA-256 AVANT tout décodage par script.
- Si le système n'est visiblement pas syllabique (pas d'exposants), la transcription suit les formes de K2.

## Partition
- N = nombre de lignes chiffrées. L (apprentissage) = lignes 1 .. floor(2N/3) ; H (tenue à l'écart) = le reste.
- Sur L seulement : ajustements de clé permis (nouvelles formes d'un signe de K1, numéros de code par contexte), déclarés
  dans `cle/DELTA-L.tsv`, gelé SHA-256 AVANT décodage de H. Le choix de la clé mesurée (K1+DELTA, K2+DELTA ou K3+DELTA) =
  meilleure couverture lexicale S sur L ; choix écrit et haché avant H.

## Mesure unique sur H
- Décodage brut (pas de réparation, 1re alternative aux {a/b}, ? et numéros exclus du dénominateur : comptés à part).
- S = part des lettres décodées de H couvertes par une segmentation en mots du lexique (programmation dynamique, maximise
  les lettres couvertes ; mots de longueur ≥ 2, plus e, a, o, i, è).
- Lexique gelé (SHA) AVANT la mesure, construit seulement à partir de : `191-clear.txt`, `reading-it.md` (mots sans crochets),
  `machiavelli-1510/v134-v125/ref_V131_opere6_ocr.txt` ; mots en minuscules, a-z.
- Témoins : 200 clés obtenues en permutant au hasard les valeurs à l'intérieur de chaque classe (vowel, base, bare, word)
  de la clé mesurée, graine 20261219 ; même transcription H, même lexique.
- Critère : VALIDÉE si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30. PARTIELLE si S ≥ 0,70 ET marge ≥ 0,30. Sinon NON VALIDÉE.
  Accord en mots rapporté, non décisif. Une seule mesure ; H grillée ensuite.
- Script de mesure testé sur `192-transcription.txt` (contrôle positif) et haché AVANT la mesure.

## Lecture
- Fiche : sûrs (sortie brute de la clé, mot du lexique ou mot italien évident) / probables {x} / restitués [x] / irrésolus ‹…›.
- Règle des 95 % (sûrs + probables) pour « lu » ; sinon partielle, signes douteux listés pour une planche (non construite ici).
