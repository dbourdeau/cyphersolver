# PREREG-0312 — Appleton 1823, feuillet chiffré (scan de l'original NARA) : test pré-enregistré de la clé JQA

Rédigé le 2026-12-03 vers 21 h 50 CET, AVANT le décodage du feuillet. Horodatage RFC 3161 : `PREREG-0312.md.tsr`
(freetsa.org ; sinon digicert), vérifié par `openssl ts -verify` (voir la fin du HANDOFF).

## 1. Ce qui est testé
La table du code JQA reconstituée par Daniel Bourdeau (cyphersolver, `targets/jqa/code_table.tsv`), **seule**, sans
aucune surcouche (ni everett, ni crawford, ni ellis, ni les nôtres), appliquée au feuillet chiffré joint à la dépêche
d'Appleton des 6 et 8 août 1823 (NARA RG 59, Despatches from US Ministers to Spain vol. 22). La table n'a pas été
construite sur ce feuillet (WAINUT n'a lu que les 18 groupes de la page 0134) : test indépendant.

## 2. Références figées (sha256)
| Objet | Référence |
|---|---|
| Dépôt de Daniel | `origin/main` = **64a0ad9f3d7a6f9c9bd185edfe7726ba456b19ce** (2026-12-03 17:05 UTC) ; dernier commit touchant la table : e687c97060d2bdc1eb6f940ffda3a075e287e889 (2026-12-01) |
| Table `code_table.tsv` (copie `cryptanalysis/c02/code_table_64a0ad9.tsv`) | **6af6b6cd3009fce37a9d411fdc82eaba53e7857f39fa8cabafaa857db0215910** |
| Transcription `cryptanalysis/c02/transcription-0312.txt` | **3ba861107ff5ecf480abdc88d7fe700078dfd00efb13409cdd8f8977ac0aa57c** |
| Lexique `cryptanalysis/c02/lexique-ford-jqa.txt` (4 875 mots) | 2e29858fd9e4e633b9dd4ca98502b26478b47dee28057d572028f180ffcb24d5 |
| Bigrammes `cryptanalysis/c02/bigrammes-ford-jqa.txt` (92 292) | 51f42a14db84005843f0ab4cf2c0bfea0e6e984930a3f0d178f856336760a9f2 |
| Script de mesure `cryptanalysis/c02/measure.py` | e7f2b1887c77fa4c8a2e9dbbbf64454bc92d56485f210544264fd3b4db3b2ddb |
| Générateur du lexique `cryptanalysis/c02/mklex.py` | e07889924c4253a1500c1aba9ec03307d0ad5a4462ba6a5025e06ec8fed8aa92 |
| Corpus source : Ford, *Writings of J. Q. Adams* vol. 3 / vol. 4 (fichiers du dépôt de Daniel) | ba785032…35ec / 3163121f…f5d0 |
| Image source Spainv22-002.tif (recto) | 2eb02a6c9c8033b60d05808a163d236ea3bd51d8ce52abfe8761f42e50a580c3 |

Lexique « anglais du début du XIXᵉ siècle » : mots des *Writings* de J. Q. Adams éd. Ford, vol. 3-4 (lettres 1801-1816,
même milieu diplomatique), fréquence ≥ 5 et longueur ≥ 3, plus 24 mots courts fermés (a, i, an, as, at, be, by, do, he,
if, in, is, it, me, my, no, of, on, or, so, to, up, us, we). Rien n'a été ajouté pour ce feuillet (ni Cortes, ni Cadiz).

## 3. Mesure unique
`python3 measure.py code_table_64a0ad9.tsv transcription-0312.txt lexique-ford-jqa.txt bigrammes-ford-jqa.txt`
1. Chaque groupe valué reçoit ses variantes (parenthèses gardées ou ôtées, alternatives « / », losange = +s/+es/-y→ies).
2. Segmentation en mots : un mot = concaténation de 1 à 6 groupes consécutifs valués, présente dans le lexique ;
   programmation dynamique maximisant les groupes couverts (à égalité, moins de mots). Le message est une seule suite.
3. Un groupe est « anglais plausible » si son mot forme avec le mot voisin immédiat (gauche ou droite, sans trou) un
   bigramme attesté dans le corpus Ford.
4. **MESURE = groupes plausibles / groupes valués** (les groupes sans valeur ou à chiffre perdu sont hors dénominateur ;
   la couverture de la table est donnée à part).

Témoins : 200 tables dont la colonne des valeurs est permutée entre les nombres (graine 20261203).
**Réussite : MESURE ≥ 0,85 ET MESURE ≥ max des 200 témoins + 0,30.** Sinon : échec, publié tel quel.

## 4. Calibration faite avant le décodage (à lire avant le résultat)
La mesure a été essayée, avant tout décodage de ce feuillet, sur trois lettres du même code déjà lues par Daniel
(transcriptions `targets/everett1825`, `crawford1813`, `ellis1839`) :

| Lettre | MESURE | max témoins |
|---|---|---|
| Everett 1825 | 0,678 | 0,114 |
| Crawford 1813 | 0,581 | 0,107 |
| Ellis 1839 | 0,473 | 0,111 |

Une première version (lexique seul, sans bigramme) donnait des témoins à 0,60 environ : elle ne séparait pas, elle a été
remplacée par la version à bigrammes. **Conséquence assumée** : avec cette mesure, le seuil absolu 0,85 n'est pas
atteint même sur des lettres acceptées comme lues ; un échec sur ce seul critère est donc attendu et ne réfuterait pas
la clé. Le critère informatif est l'écart aux témoins (+0,30). Les seuils fixés par la consigne sont gardés sans
changement ; on rapportera aussi la position de la mesure par rapport aux trois lettres de calibration.

## 5. Ce qui a été vu avant ce plan (honnêteté)
- La transcription a été faite sur l'image avant tout décodage, à une exception : pour trancher 97◊ / 970◊ en L01, les
  valeurs des 11 nombres de L01 et de 126, 1048, 620, 970 ont été lues dans la table (« the com mission of … »).
  La transcription de L01 n'a pas été modifiée après cela (97◊ retenu sur la seule graphie, identique en L06 et L09).
- La première transcription du microfilm (C01) connaissait déjà « to the mediation of England » (L10) et « the Cortes » (L6).
- Les lectures de WAINUT pour les 18 groupes de la page 0134 sont connues.
- Pas d'overlay, pas de correction de transcription après le décodage dans le calcul de la mesure : toute relecture
  ultérieure sera rapportée à part, comme post hoc.
