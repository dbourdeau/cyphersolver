# PREREG — mesure de la proposition Fable 5.2 (lot 5, run 20261111-155219) — malmberg-1713
Écrit le 2026-11-11 vers 18:00 CET, AVANT tout décodage de la page réservée p. 705 par la table Fable. Fil 🔓, agent Opus.
Fable propose, nous mesurons. Une seule mesure.

## Objet mesuré (figé)
- F = `KEY-PROPOSAL.tsv` de Fable, telle quelle (SHA de0f0ee4…) : 304 lignes ; les 4 « irrésolu » sont traités comme sans valeur ;
  « probable (prédit, non observé) » est appliqué comme les autres. Aucune retouche.
- Comparateur C = table C03/C04 telle qu'envoyée à Fable (train_pairs-envoi SHA 45d56c7b…, puis recon_pairs-envoi SHA 0abe8692…,
  recon remplace). C n'est pas jugée : elle sert seulement à dire si Fable apporte quelque chose.
- Auto-évaluation de Fable (non prise sur parole) : 125 sûrs / 151 probables / 24 prédits ; validation croisée par page : mots de glose
  0,294 (C03/C04 : 0,282 ; mélangées max 0,083) ; lecture S 67,9 % / P 25,9 % / R 1,7 % / U 4,5 % (statuts de Fable).

## Réserve (figée AVANT décodage)
- `mesure/reserve-705.txt` = section p. 705 extraite sans modification de cryptanalysis/c04/transcription_c04.txt (transcrite le 27/10,
  relecture Brice C04 : 705.16 30→36) : 18 lignes N/G. SHA 3a1432d8d466372cffbf306d2bb6e8f22b3269eb20a62d29a668c0661b4fbd99.
- `mesure/reserve-holdout_705.tsv` = holdout_705.tsv fixé le 27/10 avant tout calcul C03 (16 groupes ≥ 450 au mot net d'Erlund,
  5 empans < 450). SHA febc328b3d32b4f8f36e0ead5dc36e40043c88d3d237d2bac72a0a110e6ec25f.
- Rappel : p. 705 est grillée pour Opus (mesurée et lue en C03/C04) ; elle est neuve pour Fable (retirée de tous les fichiers envoyés,
  VERIF-portions : alertes revues, aucune fuite).

## Métriques (script `mesure/mesure_lot5.py`, SHA 5c400f04…)
- W : part des mots de glose d'Erlund (ligne G, ≥ 3 lettres, hors blancs, mots douteux et clair cité) retrouvés dans le décodage de la
  même ligne N. V : part des groupes à valeur.
- Ha : précision sur les 16 groupes ≥ 450 de holdout (valeur = mot d'Erlund, lev ≤ 1 si ≥ 4 lettres), parmi les groupes à valeur ;
  couverture rapportée. Hb : lettres des 5 empans < 450 (1 − Σ lev / Σ len).
- Témoins : 200 tables = valeurs de F permutées entre ses groupes, random.Random(1714 + i).

## Étalonnage sur l'apprentissage (fait AVANT ce prereg, sur les 9 pages envoyées ; NON probant : resubstitution)
`mesure/etalonnage_apprentissage.out` (SHA 71acb706…) : toutes pages, F : W = 0,263 (témoins moy. 0,019, max 0,040), V = 0,995 ;
C : W = 0,258, V = 0,907. Par page, max des témoins jusqu'à 0,20 (p. 698, 20 mots). Les gloses d'Erlund sont lâches : le plafond de W
est bas (≈ 0,26 même sur les pages d'apprentissage). Le seuil 0,85 de A_car ne s'applique donc pas à W.

## Critères (fixés ici)
La proposition PASSE si les trois conditions sont remplies sur p. 705 :
1. Signal : W(F) ≥ 0,15 ET W(F) ≥ max(200 témoins) + 0,10.
2. Mots du dictionnaire : Ha(F) ≥ 0,80 avec au moins 8 des 16 groupes à valeur.
3. Bas de table : Hb(F) ≥ 0,80 (seuil C03 § 4 c).
Apport par rapport à C03/C04 (rapporté, non décisif) : W(F) − W(C), Ha(F) vs Ha(C), V(F) vs V(C).
- Si elle passe : lecture par le sens de p. 705 (sûrs / probables {x} / restitués [x] / irrésolus ‹…›) ; règle de Daniel : publiable
  seulement si sûrs + probables ≥ 95 % des mots d'une portion ≥ 300 caractères, avec fiche ; sinon lecture partielle expliquée.
- Si elle échoue : conclusion ajoutée à ESSAI-OPUS.md ; rien de rétroactif.
- Dans les deux cas : entrée ajoutée au `handoff` (ajout seulement). Rien publié, rien envoyé.
