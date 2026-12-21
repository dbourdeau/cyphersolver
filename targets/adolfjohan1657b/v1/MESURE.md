# MESURE — E 1329, dépêches d'avril-mai 1657 (18/12/2026)

Protocole : PROTOCOLE-E1329.md (sha256 b10927d8…, haché 22:19 UTC, avant transcription et avant la clé).
Gels : TRANSCRIPTION-NOMBRES.tsv (4752f530…, 22:31 UTC) ; PASSAGES-TRANSLAT.tsv (159b041c…, 22:33 UTC) ; clé #2683 `key.tsv` (f7e4eb6c…, récupérée après ces deux gels) ; CLE-COMPLEMENT-OMEGA.tsv (haché avant la mesure D3).

## 1. Accord entre lecteurs (fait mesuré)
- Nombres : R1/R2 = 1562/1591 jetons = **0,982** (D1 1,000 ; D2 0,95-1,00 ; D3 0,91-0,93 ; D4 0,99). Arbitrage : ARBITRAGE-TRANSCRIPTION.md (5 corrections, une troisième lecture).
- Translat : R3/R4 divergents sur beaucoup de mots (non chiffré) ; passages établis par l'agent principal.

## 2. Mesure unique de la clé #2683 (étape M, D1 + D3)
| | valeur |
|---|---|
| Couverture D1 / D2 / D3 / D4 / total | 0,902 / 0,968 / 0,775 / 0,799 / **0,835** |
| Accord caractères (D1+D3 contre Translat) | **0,780** |
| 200 témoins (lettres permutées, graine 1657) : meilleur / moyenne | 0,228 / 0,187 |
| Critère (couv. ≥ 0,85 ET accord ≥ 0,85 ET ≥ témoin + 0,30) | **NON atteint** (couverture et accord sous 0,85 ; écart aux témoins + 0,55) |

Non couverts : le glyphe ω et ses composés (ω, ω2, ωo, ω4, 6ω, 10ω, 9ω, ω3, 2ω, ω6, 7ω… : 232 jetons, D3-D4 seulement), 30 (28) et 60 (19).

## 3. Étape R (holdout D3, mesure unique)
Clé = #2683 + 30, 60 nulles (paires D1) + 11 codes ω tirés du contexte allemand de D4 (jamais de D3). Écart déclaré : D4 au lieu de paires D1+D4 (D1 n'a aucun ω).
| | valeur |
|---|---|
| Couverture D3 | 0,991 |
| Accord caractères D3 contre Translat | **0,834** |
| 200 témoins (graine 1658) : meilleur / moyenne | 0,287 / 0,211 |
| Critère (≥ 0,85 ET ≥ témoin + 0,30) | **NON atteint** de 0,016 (écart aux témoins + 0,55 : atteint) |

## 4. Analyse (pas un fait mesuré)
- La clé de #2683 est **le même système** : sur D1, sans aucun ajout, elle rend « trouppen ein versuch auff die littwische zu thun », « ernst », « das muscowitische wesen », « herrn graf schlippenbachen ». Le manque de couverture vient d'une **bande de codes ω** propre à la main des dépêches du 26 avril et du 4 mai (homophones e, s, l, r, d, h, f, u, i + nulle), absente de #2683.
- Le manque d'accord vient surtout de **mes passages du Translat**, lus sur une cursive difficile : en D3, P06s04, le déchiffrement donne « besetzung hiesiger [p]lätze » là où j'avais lu au Translat « beforderung hiesiger glücklichen » ; P01s02 « von dem Kassokin » contre « von den Kossakken ». Ce n'est pas une correction rétroactive : la portion D3 est grillée et le critère reste non atteint.
- Après complément, couverture totale 1583/1592 = **0,994** (9 jetons non lus : {c}, ww, 1ω, 5ω, 90, 200 ×2, 201, ?).
- Modèle de langue : aucun (le brief prévoyait du suédois ; le clair est **allemand**). Le Translat d'époque a servi de référence.
- Écart #1014 : gels locaux seulement (aucune écriture GitHub permise).
