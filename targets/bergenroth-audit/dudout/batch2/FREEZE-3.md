# FREEZE 3 — lot 2 (D6 = PTR 52/44, CSP I 133 ; D7 = PTR 52/128, CSP I 157), 29/11/2026

Gel des lectures à l'aveugle, des contrôles et des arbitrages, AVANT toute ouverture des témoins du lot 2
(`temoins-lot2/`, BHO/CSP, W-P). Empreinte = SHA-256 de `FREEZE-3-manifest.sha256`. ✉ la poste sur #1023 ; la
comparaison n'a lieu qu'après.

## État gelé (mesure principale = `Dx/transcription-mesure.tsv`)
| | L1 sûrs (hors clair) | après coherence.py | après règle 5 (échantillon) | variante B (C en lettres) |
|---|---|---|---|---|
| D6 img01 (img02 exclue : code à groupes, « clé inadaptée ») | 45 nombres | 45 | **9** (5/20 divergents) | 9 |
| D7 | 80 nombres + 57 signes | 55 + 57 | **16 + 57 = 73** (4/20 divergents) | 98 |
| lot | 182 | 157 | **82** | 107 |

- Règle 5 déclenchée dans les deux dépêches.
  - D6 : 4 des 5 divergences semblent tenir à la LOCALISATION. Le rang n compte les mots en clair, mais les deux lecteurs ne les ont pas numérotés de la même façon. Une seule divergence porte sur la forme : 2264 / 2263.
  - D7 : 2 divergences sont de vraies erreurs de forme, `r` lu par L1 contre `ır` lu par L2 (1694 / 1794), soit le type d'erreur de D5. Les 2 autres portent sur le compte des jambages de 638.
  - La règle a été appliquée telle que gelée.
- Arbitrage des doutes : D6, 28 retenus sur 30 ; D7, 26 retenus sur 39 ; le reste en N. Un doute retenu reste {probable} : il n'entre jamais au dénominateur des « sûrs ».
- Seuil de 300 mots non atteint (82 unités sûres ; 107 en variante B). Les résultats seront rapportés avec intervalles, sans ajout de dépêche (PREREG-LOT2 §5).
- Leçon de méthode, constatée sans témoin : à ≈ 1 000 px, la règle 5 rend presque tous les nombres à ligature
  « probables ». La mesure des nombres K1 de Bergenroth demande des images AGS à plus haute résolution.

## Déclarations gelées avant ce freeze
`PREREG-LOT2.md` (16:22) et `DECLARATIONS-AVANT-FREEZE3.md` (16:41), dans `../pilote/GEL.md`.

## Note sur `tools/arbitrage.py`
Après le premier passage, la comparaison des choix non numériques (accord textuel) a été corrigée. Ce changement est antérieur à tout témoin.
