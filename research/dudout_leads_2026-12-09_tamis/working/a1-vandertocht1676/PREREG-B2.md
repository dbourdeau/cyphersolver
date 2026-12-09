# PREREG B2 — Van der Tocht → Fagel, Wittstock 19/29 juin 1676 (NA 3.01.18 inv. 270, v0048 droite + v0049)
Rédigé le 2026-12-08 par l'agent 🔓, AVANT toute ouverture de v0047-v0050 (aucune vignette ni aucun recadrage n'en a été fait).

## Objets figés (sha256 dans PREREG-B2.sha256)
- ../TABLE-CLE.tsv (dbf6dd3574c463cb31baa6501008acbb2ba0fd6162c757d6c320c9f8ff773b9a) — table tirée des gloses d'époque des lettres d'août (v0108) et de novembre (v0158-0159).
- KEY-B2.tsv — clé appliquée : 24 codes-mots (sûrs + douteux de TABLE-CLE) + 19 codes-lettres sans conflit (40 et 20 exclus).
- corpus_ref_paets_readings.txt — lexique néerlandais de référence indépendant (lectures Paets 1674-1675, PR #1470/#1486/#1488, 801 formes ≥ 2 lettres après repli ij→y, sans accents) ; on y ajoute les mots des valeurs de la clé.
- build_and_score.py — décodage + métrique + témoins.

## Transcription (étape 2, après hachage et horodatage de ce PREREG)
Tous les groupes chiffrés de la lettre, passage par passage, une ligne par passage, lus sur v0048-0049 ; ꝏ écrit 0 ; lettres isolées gardées comme groupes. Transcription figée (sha256) AVANT tout décodage. Pas de clair d'époque connu.

## Métrique (unique, décisive) — S lexicale
Décodage avec KEY-B2 : chaque code-mot = une unité ; une suite de codes-lettres consécutifs = une unité (lettres concaténées) ; **un groupe absent de la clé = échec** (unité ‹irrésolu›, coupe la suite). S = part des groupes appartenant à une unité dont tous les mots sont dans le lexique de référence. Dénominateur : tous les groupes transcrits (lettres isolées comprises).
## Témoins : 200 clés obtenues en permutant les valeurs de KEY-B2 sur ses codes (graine 20261208), même transcription, même métrique.
## Critère (fixe, jamais assoupli, une seule exécution) : S ≥ 0,85 ET S ≥ meilleur témoin + 0,30.

## Étalonnage fait AVANT (non décisif, circulaire) — calib_N.txt (16 passages de la lettre de novembre, 91 groupes)
S = 0,462 ; témoins méd. 0,363, p99 0,462, max 0,484 ; couverture 0,626. ⇒ **Prédiction écrite d'avance : le critère NE sera PAS atteint.** La table est surtout faite de codes-mots (la métrique les accepte aussi sous permutation) et ses codes-lettres sont trop peu nombreux ; la mesure ne peut pas valider cette clé sur un texte neuf. On l'exécute quand même une fois, comme demandé, et son résultat sera rapporté tel quel.

## 300 caractères et statut
Lettre annoncée : une dizaine de courts passages. Estimation du clair = somme (longueur de la valeur si connue ; 1 par groupe ≤ 2 chiffres inconnu ; 5 par groupe à 3 chiffres inconnu). Il est probable qu'on reste sous 300 caractères lus ; **quel que soit S, le résultat sera « lecture partielle » et non « lu »** si (a) le critère n'est pas atteint, ou (b) moins de 300 caractères, ou (c) moins de 95 % des mots sûrs (règle de Daniel). Seuls les mots donnés par des codes à attestation sûre dans TABLE-CLE seront notés « sûrs » ; les codes douteux → {probable} ; restitutions par le contexte → [restitué] ; groupes absents → ‹irrésolu›.
## Interdits rappelés : rien publié, rien envoyé, aucune PR ; images NA privées.
