# Planche cobham-0212 — relecture aveugle LETTRE PAR LETTRE (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout. Dossier `cobham-1588` (au compte de Daniel Bourdeau, `targets/cobham1588`).
Sources lues : `HANDOFF.md`, `NOTATION-signes.md`, `ADDENDUM-ARBITRAGE-PR1140.md` (36 écarts de la PR #1140 de prabal-rje, dont 18 indécidables),
`LECTURE-R8492.md`, `LECTURE-R8495.md`, `LECTURE-R8496.md`, `R849*_chiffre.tsv`, clés (`cle_R8489_f78r.tsv`, `cle_R8490_derivee.tsv`,
`cle_R8492_derivee.tsv`, `R8495_cle_derivee.tsv`, `R8496_cle_derivee.tsv`). **Aucun fichier gelé n'est modifié.**
Modèle copié : planche rosamonde-lettres-0212 (`wenmi/AUDIT-PAGES-2911/brouillons/lettres-0212/`).
🔴 Images DECODE (R8492 f. 88r, R8495 f. 92r, R8496 f. 96v, sur SPOF_2 `_decode-divers/`) : recherche privée seulement. Vignettes seulement dans
`_planches-serve/cobham-0212/` (réseau local) et sur SPOF_2 ; jamais dans un dépôt, une PR ou le site.
Noyau : `scripts/planche_core.py`, copie TELLE QUELLE de `montpellier-h258/terlon-1670/planche-0312/scripts/planche_core.py` (sha256 6071fb5c…7529,
non modifié). Spécification : `spec.json` (`scripts/make_spec.py`), hachée avec ce fichier et les scripts dans `REGLE-SELECTION.sha256`.
Correspondance réponse → forme : SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/planches-prive/cobham-0212/cle-PRIVEE-cobham-0212.json`,
jamais chargée dans la page.

## Présentation (consigne de Brice)
Un signe par question : la ligne (voisins visibles, cadre rouge) puis le signe isolé agrandi (le reste flouté). Ni glose, ni clair proposé, ni valeur.
Options = FORMES de la même main prises dans des groupes sûrs de la même lettre ; quand la lettre n'en a pas, une autre lettre de Cobham de la
même main (R8492, R8495, R8496 : même secrétaire, même chiffre), notée dans la vignette (« autre lettre / même main »). Jamais une cible ni un
contrôle (vérifié par un garde-fou dans make_spec.py). Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ;
pas un signe (tache, trait) ; remarque libre. Graines : questions 20261205, options 20261206.

## Cibles (8)
### A. Vrais doutes de forme parmi les 18 indécidables de l'addendum (5 sur 5)
Exclus : les 7 étiquettes (ρ M/Y : E01, E10, E21, E22, R08, R16 ; Γ r/T : C01) et les 6 choix au sens dans nos {a|b} de R8496 (C04, C06, C07, C08, C10, C11 ;
une partie revient en B, sous l'angle de notre propre lecture).

| code | position | nous (gelé) → prabal | formes proposées |
|---|---|---|---|
| T01 | R8492 f. 88r l. 7, E14 : 2e lettre de « or » devant `L I` | r du clair → 7 du chiffre (`O 7`) | 7 (2 : E03 the, E15a divers) ; r du clair (2 : « promised » l. 2, l. 7) |
| T02 | R8492 l. 10, E18a pos 2 | `{7|I}` → Q | 7 (2) ; I (2 : divers, in) ; Q (2 : acont, Italian) |
| T03 | R8492 l. 14, E24b dernier signe (⅃) | `{I|E}` → E | I (2) ; E (2 : E14c the ; R8495 inprisoned, autre lettre) |
| T04 | R8495 f. 92r l. 14, R07 : tiret après E | `B` (signe) → pied prolongé du E | B (1 : Bridgis, seul B sûr) ; « pas un signe » = lecture de prabal |
| T05 | R8495 l. 21, R14 pos 1 (après « too ») | d du chiffre → t du clair (« to ») | d (1 : inprisoned, seul d sûr) ; t du clair (2 : « there », « late », l. 21) |

T01 et T05 opposent une forme du chiffre à une lettre du CLAIR de la même main (même page) : c'est l'objet même de l'écart (chiffre ou clair ?).
Le contexte de ces deux questions montre donc des mots en clair voisins (inévitable) ; aucune valeur n'est proposée.
R07 : le point « · » avant E est l'autre moitié de l'écart ; il n'est pas questionné (un signe par question) et reste indécidable.

### B. R8496 : une seule lettre fait passer un mot de {probable} à sûr, ou de ‹irrésolu› à lu (base : recompte de l'addendum, 32 mots,
8 sûrs / 18 probables / 1 restitué / 5 irrésolus = 81 %)
| code | position | lecture actuelle | ce que la forme décide |
|---|---|---|---|
| T06 | C02b pos 1 `R` de `R N` (l. 2) | ‹on› irrésolu | I → « with in » = *within* (I = i, clé gelée) : ‹irrésolu› → **sûr** ; seule cible qui rapproche du seuil |
| T07 | C04b pos 2 `S` de `I S R N` (l. 3) | {Ihon} probable (S = h, C) | h (ϸ, clé gelée) → **sûr** |
| T08 | C06d pos 2 `{Q|7}` de `L {Q|7} O I` (l. 4) | {Ladi} probable (choix au sens) | Q (= a, A) → **sûr** |

Options : T06 R (2 : of l. 4, so l. 10) / I (3 : with ; R8495 inprisoned, Bridgis) ; T07 h (3 : the, with, for) / L (2 : letters ; R8495 inprisoned) ;
T08 7 (3 : Roper ; R8492 the, divers) / Q (2 : R8492 acont, Italian — **R8496 n'a aucun Q dans un mot sûr**).
T07 : S n'existe qu'une fois dans R8496 ; l'option « S » n'est donc pas offerte (« aucune / autre forme » la couvre). La forme d'équilibrage est h.

### Écartés (avec raison)
- C04c {preist} (X = i, C) : aucun X dans un groupe sûr de R8496, R8495 ou R8492 ; question de formes impossible.
- C07a {written} (T = e, B) : aucun T dans un groupe sûr ; T et 7 = e de toute façon (le mot ne devient pas sûr par la forme seule si T).
- C08b ‹treter + 1 signe› (`{P|Y}` final) : aucun P ni ρ dans un groupe sûr ; seul « pas un signe » changerait le mot.
- C01b {Erlle}, C06c' {the} (Γ = e/a) : étiquette, pas une forme. C01d {Westmurland}, C04a {servant}, C05 {treater}, C07c {England}, C08a {crafti},
  C11a {captan} : au moins deux positions douteuses, une seule lettre ne suffit pas. C07b {into}, C10c {ever} : lettre manquante, pas une forme.
  C01e {passed} : T = e (B) ou Γ = e (B), aucun des deux de force A. C09 {witte} : doute de sens, pas de forme.

## Contrôles cachés (3), présentés comme les cibles, mêlés à elles
K1 = R8496 C03 Roper pos 3, L (formes h / L, attendu L ; mot confirmé par le post-scriptum en clair « one roper ») ;
K2 = R8496 C01c of, R (formes R / I, attendu R ; « of » lu par nous, Daniel et prabal) ;
K3 = R8496 C01a the, 7 (formes 7 / Q, attendu 7 ; « the » lu par les trois lecteurs).
Seuil : **2 contrôles manqués ou plus → planche non utilisée** (aucune modification) ; **1 manqué → seules les réponses qui CONFIRMENT la lecture
actuelle comptent** (T01 r, T02 7 ou I, T03 I, T04 B, T05 d, T06 R, T08 Q ; T07 n'a pas de forme « actuelle » : non retenue).

## Effets écrits d'avance (une réponse = la forme choisie ; remarques = notes, jamais une valeur)
« impossible à distinguer », « illisible », « aucune / autre forme » = indécis (sauf T04 : « pas un signe » = forme de prabal ; T07 « aucune / autre » = S gardé).
1. Écarts (T01–T05) : forme « nous » → verdict **nous** ; forme « prabal » → verdict **lui** ; indécis → reste **indécidable**.
   T02 : 7 ou I → nous ; Q → lui. T04 : B → nous ; « pas un signe » → lui.
   Conséquences de lecture (versionnées, jamais dans les fichiers gelés) :
   - T01 lui (7 du chiffre, donc `O 7 L I u 7 V`) → R8492 [deliver] restitué devient **deliver** sûr (O = d A, 7 = e, L, I, u = v, V = r : clé) ; R8492 20/55 → 21/55.
   - T02 lui (Q) → R8492 E18a `L Q V G Γ` = {large} probable (Γ = e, B) : ‹irrésolu› → lu ; R8492 → 21/55 (22/55 avec T01).
   - T03, T04, T05 : verdict seulement ; aucun mot ne change de catégorie (E24b {France} reste probable ; R07, R14 restent irrésolus).
   - Nouveau décompte de l'addendum, au mieux pour nous (5 nous) : 11 / 12 / 13 ; au mieux pour lui : 6 / 17 / 13 ; inchangé si tout est indécis.
2. R8496 (T06–T08) : forme qui « fait passer » → le mot change comme dans le tableau B ; toute autre réponse → le mot **reste dans son état**
   (‹on› irrésolu, {Ihon} et {Ladi} probables) : une forme seule ne déclasse pas un mot lu par le sens.
   Au mieux : 8 → 11 sûrs, 18 → 16 probables, irrésolus 5 → 4, **26/32 → 27/32 = 84 %**. Au pire : inchangé, 81 %.
   **Seuil de Daniel non atteint dans tous les cas** (84 % < 95 %, et 159 signes < 300) : R8496 reste *read in part*.
3. Les transcriptions gelées ne sont jamais modifiées ; les résultats vont dans un addendum daté, haché (`ADDENDUM-PLANCHE-0212.md`).
4. **Une seule mesure** : aucune seconde planche sur ces positions, quelle que soit la réponse.

11 questions (8 cibles + 3 contrôles). Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; les 8 cibles et 3 contrôles sont découpables.
- Boîtes recalées (la v1 débordait sur un voisin ou coupait le signe) : T07 (S, sans le pied du I qui précède), K1 (L de Roper, boucle entière),
  K3 (7 de the, sans le ϸ). Exemples recalés : I de « with » (R8496 : la v1 tombait sur le W), I de « inprisoned » (R8495 : la v1 montrait le V),
  L de « letters », h de « the ».
- Exemples retirés : r du clair de « promised » l. 2 (R8492 : lettre douteuse, liée au o) → r du clair = 1 exemple ; t de « late » (R8495 : ligature tt)
  → t du clair = 1 exemple.
- Remarque notée d'avance : dans R8492, Q (acont, Italian) et 7 (the, divers) sont des formes très proches ; « impossible à distinguer » y est
  attendu pour T02 et laisse E18 indécidable (§ effets 1). T04 n'a qu'une forme (B) : le choix de prabal est « pas un signe ».
- Spécification : `spec-v2.json` (scripts/make_spec.py modifié) ; hachés dans REGLE-SELECTION-v2.sha256. 11 questions (8 cibles + 3 contrôles).
