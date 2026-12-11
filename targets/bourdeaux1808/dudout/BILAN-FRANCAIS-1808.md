# BILAN-FRANCAIS-1808 — inv. 319 (Bourdeaux, Saint-Pétersbourg 1808) : répertoire FRANÇAIS — 05/12/2026 (fil 🔓, agent Opus 5.5)
Aucune mesure. Réserve L319-0557 (vues 0557-0560) jamais ouverte, lue ni envoyée. Travail dans `inv319-fr/`.
Toutes les lectures ci-dessous viennent d'agents IA (sous-agents Opus et Opus par API) ; aucune n'est relue par une personne.

## 1. Transcription (HD 5000 px, vues 0537-0556 seulement)
- Chiffres : N° 5 (0537R 16 l., 0538L 18 l., 0540R 17 l., 0541L 2 l.) = **593 groupes** ; N° 9 (0553R 16 l., 0554L 18 l., 0556R 7 l.) = **464 groupes**.
- Deux passes aveugles indépendantes (sous-agents Opus A et B, CONSIGNE-PASSE-319.md 9bc614c1…), règle d'arbitrage figée et hachée
  AVANT les passes (REGLE-ARBITRAGE-319.md e879b8a3…, GEL-REGLE-319.sha256). Accord A/B : 95,0 / 96,6 / 96,4 / 100 / 97,8 / 97,1 / 98,6 %.
  32 désaccords → arbitre C (17 A, 9 B, 6 autres ; transcriptions/arbitrage-319.tsv). Fusion scripts/fusion319.py, gel GELS-319.sha256.
- Marques vues : `~`, `v`, `"`, `:`, `=`, `+`, sans marque ; `'` quasi absent (sans doute un `"` incomplet ou le drapeau du 5) ;
  une forme « ⁴ » = variante de `"` (avis de C) ; tirets `--` sur la ligne = séparateurs, pas des marques.
- Copies au net françaises : 2 passes indépendantes (identiques aux mots près), clairs/N05-clair.txt (401 mots) et N09-clair.txt
  (312 mots), GELS-319-clairs.sha256 ; réclame « d'un » retirée.

## 2. Table v0 par clair connu (locale)
- Alignements (2 sous-agents Opus, CONSIGNE-ALIGNEMENT-319.md aa91b5be…, **sans utiliser marque ni ordre numérique**) : N05 172 HIGH / 264 MED /
  157 LOW ; N09 83 / 162 / 219. Un brouillon N09 antérieur au redémarrage de session (origine non tracée) a été mis de côté
  (alignements/N09-align-brouillon-0958.tsv).
- TABLE-FR-v0.tsv : 616 codes (77 HIGH, 322 MED, 217 LOW), règle dans scripts/table_fr_v0.py ; GEL-TABLE-FR-v0.sha256 (d97bb60e…).
- Les deux lettres ont un préambule de 14-16 groupes et une queue de 13-17 groupes sans équivalent dans la copie (nuls probables).
- ~1,4 groupe par mot ; nomenclateur largement syllabique (-ment 459v, -ent 446", -tion 257:, an 385~).

## 3. Structure : marque = section alphabétique (constat a posteriori)
| marque | section | repères |
|---|---|---|
| `~` | A – D | à, avec, avoir, Cependant, choses, comme, contre, Cour, Dépêche, dit, doit |
| `"` | D – I | dans, des, du, est, et, faut, encore, état, Guerre, haute, hommes, ici |
| `v` | I – O | influence, Ils, les, l'on, ménace, Monsieur, mois, mot, ne, opposé, où |
| sans | O – S | paroit, Parti, plus, pour, que, qui, Ro-, se, seigneurs, selon, Système |
| `:` | S – V | soutien-, sont, sous, tout, Traité, très, va, voir |
| `+` | noms / titres | l'Empereur, L'Ambassadeur, Angleterre, Russie, Suède |
| `=` | rare | de, et, France ; grappes en préambule/queue |
Nombres croissants dans la section (tau de Kendall sur HIGH : `~` 0,86, sans marque 0,56, `v` 0,47, `"` 0,44) ; homophones des mots fréquents partout.
**Témoins** (TEMOINS-FR-v0.txt, scripts temoins_fr*.py, graine 1808) :
- 200 alignements aléatoires (mots du clair répartis au hasard sur les groupes, ordre conservé) : cohérence des codes répétés 0,478 réel
  contre 0,169 au plus (rang 0/200) ; codes répétés concordants : 26 réels contre 0,1 en moyenne aux témoins.
- 200 permutations des valeurs de la table v0 HIGH+MED : information mutuelle marque × initiale 1,28 bit contre 0,66 au plus (0/200) ;
  tau moyen 0,198 contre 0,195 au plus (au ras du témoin : l'ordre numérique est réel mais bruité par les MED).
- Opus API (sur sa v1) : 90 % des mots entiers HIGH/MED dans la section de leur marque (hasard ≈ 20-25 %).

## 4. Comparaison avec 1799-1800 (inv. 363)
Même construction (nombres 1-3 chiffres + marque suscrite qui fait partie du code ; marque = section alphabétique ; nombres croissants
dans la section ; homophones des mots fréquents ; syllabes), **autre répertoire** : langue française, et les sections ne sont pas
portées par les mêmes marques (1799 : `+` A-C, sans marque D…, `=` G-M, `~` M-P, `v` R-V, `:` W-Z, `"` noms ; 1808 : `~` A-D, `"` D-I,
`v` I-O, sans marque O-S, `:` S-V, `+` noms). Aucune valeur commune vérifiable entre les deux tables (langues différentes).

## 5. Passage Opus API (opus-319-fr-0512/out/20261205-105631)
1 requête, end_turn, **2,37 USD** (ledger 324,84 / 400 USD ; copie ledger.before-bourdeaux319-fr-opus-0512-20261205.json). Dry-run fait,
cap 5 USD, aucun mot interdit (« retenue » corrigé dans les copies envoyées), images = 12 demi-pages de chiffre HD < 1 Mo ; aucune vue ≥ 0557.
Livré : KEY-FR-v1 (687 codes : **170 HIGH, 247 MED, 270 LOW**), ALIGN-N05/N09-v1, SECTIONS-FR.md, PREAMBULE-QUEUE.md (copiés dans inv319-fr/,
suffixe -opus). Couverture HIGH+MED : 73,5 % des groupes de N05, 61,2 % de N09 (68,1 % des 1 057 groupes) → au-dessus du seuil de
blocage (~60 %) : **pas de passage Fable**.
Points ouverts signalés par Opus : 822v 537v (« N.° 2 » en N05, « Impériale à » en N09) ; 980~ ; fin de N09 (6/8 valeurs hors
section → décalage possible) ; 5 paires « même nombre, marques différentes, même valeur » (115/115v, 145/145v, 521"/521~,
733"/733v, 99+/99=) à revérifier sur image ; préambule et queue = nuls probables.

## 6. Table finale et PREREG
- Table mesurée : **inv319-fr/TABLE-FR-v1-HIGH.tsv** (170 codes HIGH) sha256 018384e22188da5779e7cb18b2d420ac91dcfbd0b8644143f5f4bd8e442f6662 ;
  référence HIGH+MED : TABLE-FR-v1.tsv (417 codes, 26c6f9f4…) ; gels dans inv319-fr/GEL-TABLE-FR-v1.sha256.
- Choix HIGH seul : sur les lettres d'entraînement (in-sample, pas une validation), HIGH donne 0,96 / 0,91 (175 / 86 mots décodés),
  HIGH+MED 0,91 / 0,78 → HIGH+MED n'atteindrait pas 0,85 même en entraînement.
- **PREREG-L319-0557.md réécrit** pour la table française (sha256 4f788ce0ee970b33e389278d3c4d002b70b0bfaa0421de0b40ad2a48fb014a18),
  ancienne version gardée (PREREG-L319-0557-v0-table363-non-horodate.md). **Ni horodaté ni mesuré** : à faire par Brice.
- Risque : sur une lettre neuve, le nombre de mots décodés par la classe HIGH sera plus faible (≈ 15-30 % des groupes) ; si la lettre
  est courte, la mesure peut finir « non concluant » (< 40 mots).
