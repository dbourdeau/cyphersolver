# PREREG — Hill → Stephen, câble du 17 janvier 1893 (MNHS 00698/pdf/6206.pdf), portion réservée

Écrit le 2026-12-08, AVANT toute transcription de 6206 (seules les vignettes 110 dpi n'ont pas été ouvertes ; aucun
mot de 6206 n'a été décodé par nous). Développement fait uniquement sur 6186 (15/01) et 6193 (16/01), et 6202 (Daly).

## Hypothèse testée
Code = Robert Slater, *Telegraphic Code, to ensure secrecy in the transmission of telegrams*, 4ᵉ éd., New York,
American Code Company, 1890 (LoC HE7675 .S6 1890, LCCN 24016418 ; archive.org `slaterroberttele00unse`),
« toutes éditions imprimées sur des planches identiques ». Chaque mot de code = mot du vocabulaire dont le n° vaut
n(clair) + K, mod 25000. Pour les câbles Hill → Stephen : **K = 200** (fixé sur 6186/6193 ; déjà signalé par
D. Bourdeau dans l'entrée du catalogue, 07/12/2026).

## Portion réservée
Les 3 pages de 6206.pdf (SHA-256 459a9f2fcffa6bbe8276d2afac797d38c7dbf743a005fbdd9cc51cbf697e40ed), transcrites
intégralement après horodatage, mot à mot, en retenant pour chaque mot la lecture visuelle la plus probable
(sans consulter le décodage pendant la transcription) ; fichier `transcription/6206.txt`, haché avant la mesure.

## Mesure (une seule passe)
`scripts/measure.py` (SHA-256 6ef9c88842212ec5b0cc4faa7d736aa4d1ff9841466aab35a2e5971847c65e76) avec :
- vocabulaire `sources/vocab.json` (8012f9e0…5ea39) + `sources/vocab_patch.json` (101ba5aa…6e91c) — OCR 1890+1888 ;
- corpus de référence indépendant : J. J. Hill, *Highways of Progress* (1910), OCR archive.org
  `highwaysofprogre00hilluoft` (e4c87733…7448f) ;
- candidats-code = mots de 6206 absents du corpus Hill 1910 et dont le n° Slater est connu (exact, ou après retrait
  d'un suffixe s/es/ed/ing/ly) ;
- succès = mot décodé (n − K mod 25000) présent dans le vocabulaire du corpus Hill 1910 (`--top 8000` = tous les types) ;
- S = succès / candidats ;
- témoins : 200 décalages K' tirés par `random.Random(20261208)` dans [1, 24999], |K' − 200| ≥ 5.
Commande : `measure.py ../sources/vocab.json ../sources/hill_highways1910_djvu.txt ../transcription/6206.txt 200 --witnesses 200 --seed 20261208 --top 8000 --verbose`

## Critère
**PASS** si S ≥ 0,85 **et** S ≥ max(témoins) + 0,30. Sinon FAIL. Pas de seconde passe ; toute correction de
transcription postérieure sera déclarée et ne changera pas le verdict.

Calibration (exploration, non réservée) : 6186+6193 → S = 0,896, témoins max 0,321 (K=188), médiane 0,176.
