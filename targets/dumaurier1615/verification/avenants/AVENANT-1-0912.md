# AVENANT (validation/AVENANT-1-0912.md) — deuxième avenant à la règle de mesure (après mesure/AVENANT-1.md) — remise de la glose dans l'ordre de lecture
Rédigé le 09/12/2026, AVANT tout calcul avec la règle corrigée, avant toute mesure, avant toute transcription de la glose des vues 430-431.
Décision déléguée par Brice au coordinateur (option 1). Portion réservée : **vues 430-431, intactes** (aucune image ouverte, aucune glose transcrite).

## Défaut
Règle 6 de tools/mesure_v2.py : la glose est triée (page, côté, y brut du mot, x). Deux mots d'une même ligne d'écriture ont des y légèrement différents
(écriture inclinée) : ils sont permutés, le LCS contre le décodé (lu dans l'ordre de lecture) perd ≈ 0,09-0,14 sur S ET sur la marge des témoins.
Diagnostic fait sur les pages d'entraînement seulement (cle/DIAG-CV-A-v4.txt : LIGNE vs FIXE).

## Correction exacte (une seule règle touchée ; sha256 mesure_v2.py = fa666903aba020ad5f47909809cd4b02bb3f1abdae21b8eb9548ded184ddf07f ; sha256 mesure_v2_av1.py = 27afe4cf903a0d07ad772eb32183fa2c6463f70ac2068ae346d9ab6533c13a0d)
Regrouper les mots de glose, déjà triés (page, côté, y), en lignes consécutives de même page et même côté dont |y − moyenne y de la ligne| ≤ 25 px, puis trier chaque ligne par x_debut.
Tout le reste est inchangé (règles 1-5, 7-8 : couverture, S = LCS/décodé, 200 témoins seed 1615, PASS si S ≥ 0,85 ET S ≥ max témoins + 0,30).
Diff de tools/mesure_v2.py -> tools/mesure_v2_av1.py :
```
143a144,157
> def reading_order(words, tol=25):
>     """AVENANT 2 a la regle 6 : mots deja tries (page, cote, y) ; on regroupe en lignes consecutives (meme page et meme cote, |y - moyenne de la ligne| <= tol px)
>     puis on trie chaque ligne par x_debut."""
>     lines, cur = [], []
>     for w in words:
>         if cur and (w['page'], w['side']) == (cur[-1]['page'], cur[-1]['side']) and abs(w['y'] - sum(c['y'] for c in cur) / len(cur)) <= tol:
>             cur.append(w)
>         else:
>             if cur: lines.append(cur)
>             cur = [w]
>     if cur: lines.append(cur)
>     return [w for l in lines for w in sorted(l, key=lambda w: w['x0'])]
> 
> 
150c164,165
<     words.sort(key=lambda w: (ok(w), w['x0']))
---
>     words.sort(key=ok)
>     words = reading_order(words)  # AVENANT 2 (09/12) : ordre de lecture (lignes a +-25 px, puis x)
```
## Condition de mesure (fixée ici)
1. Validation croisée avec la règle corrigée (tools/cv_v5.py, mesure_v2_av1), pages d'entraînement 409-425 seulement, FIXE (= score corrigé) et LIGNE.
2. **Mesure unique sur 430-431 seulement si la validation croisée FIXE corrigée (poolée) est ≥ 0,88.** Dans ce cas : gel de la clé (sha256 + horodatage DigiCert), PUIS transcription de la glose, puis mesure unique ; PASS si S ≥ 0,85 et S ≥ max(200 témoins) + 0,30.
3. Sinon : PAUSE. La dernière portion n'est pas grillée ; le HANDOFF dit ce qui bloque.
