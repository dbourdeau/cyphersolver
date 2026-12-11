# Planche cobham-fable-0212 — comparaisons de formes proposées par Fable (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026 ~23 h 30, pour Brice Dudout. Dossier `cobham-1588` (au compte de Daniel Bourdeau, `targets/cobham1588`).
Décision de Brice (02/12) : vérifier les propositions de Fable par une planche de formes **avant** de dire à Daniel « R07 = letters » sur #1140.
Sources lues : `HANDOFF.md`, `RESULTAT-fable-0212.md`, `ADDENDUM-PLANCHE-0212.md`, `planche-0212/REGLE-SELECTION.md` (+ spec-v2.json),
`PISTES-AUTO/fable-api/lots/cobham-0212/out/20261202-230820/INDECIDABLES-4.md`, `R849[256]_chiffre.tsv`, passes 1/2, `LECTURE-R849[256].md`,
`R8492_arbitrage.md`. **Aucun fichier gelé n'est modifié.**
Noyau : `scripts/planche_core.py`, copie TELLE QUELLE de `../planche-0212/scripts/planche_core.py` (sha256 6071fb5c06b67c4dc4b027599e993e327566572c9c76e52df3246d61a9d97529).
Spécification : `spec.json` (`scripts/make_spec.py`) ; hachés avec ce fichier et les scripts dans `REGLE-SELECTION.sha256` (+ horodatage freetsa `.tsq/.tsr`).
🔴 Images DECODE (R8492 f. 88r, R8495 f. 92r, R8496 f. 96v, SPOF_2 `_decode-divers/`) : recherche privée. Vignettes seulement sur SPOF_2
`planches-prive/cobham-fable-0212/build/` et dans `_planches-serve/cobham-fable-0212/` servi sur 127.0.0.1:8831 ; jamais dépôt, PR, site, artifact, mail, zip.
Correspondance réponse → forme : SPOF_2 `planches-prive/cobham-fable-0212/cle-PRIVEE-cobham-fable-0212.json`, jamais chargée dans la page.

## Écart déclaré au protocole de la planche cobham-0212
La règle de cobham-0212 (§ effets 4) disait « une seule mesure : aucune seconde planche sur ces positions ». Quatre des cinq cibles ci-dessous
(R07, R14, E14, E24b) sont les positions T04, T05, T01, T03 de cette planche. **Brice décide le 02/12 de les reposer**, avec les COMPARAISONS
proposées par Fable (et non les mêmes options). En conséquence :
- le dépouillement de cobham-0212 (`ADDENDUM-PLANCHE-0212.md`, 4 indécidables) reste acquis et n'est pas réécrit ;
- cette planche est une **2e mesure distincte**, rapportée comme telle (« après relecture Fable »), jamais fusionnée avec la première ;
- exposition déclarée : Brice a déjà vu ces signes (planche du 02/12, 21 h 49) ; il a pu lire les propositions de Fable. Ce n'est donc pas une
  lecture aveugle des positions, seulement des formes (étiquettes neutres, aucune valeur, aucune glose dans la page) ;
- une seule mesure pour CETTE planche : pas de 3e planche sur ces positions, quelle que soit la réponse.

## Présentation
Un signe par question : la ligne (voisins visibles, cadre rouge) puis le signe isolé agrandi (le reste flouté). Ni glose, ni clair proposé, ni valeur.
Options = FORMES de la même main découpées sur les scans (étiquettes « forme 1, 2, 3 »), jamais une cible ni un contrôle de la planche
(garde-fou dans make_spec.py). Options texte du noyau, toujours présentes : **aucune / autre forme** ; impossible à distinguer ; illisible ;
pas un signe (tache, trait) ; remarque libre. Graines : questions 20261211, options 20261212.

## Cibles (5) — les comparaisons de Fable
| code | position | ce que Fable propose | formes offertes (exemples) |
|---|---|---|---|
| R07P | R8495 f. 92r l. 14, R07 `L 7 A n · E B V A` : le tiret « B » SEUL | le B est le bout prolongé du pied du E | **B** (3 longs tirets isolés : Bridgis R13 sûr ; R12 ; R15 — B dans les deux passes) ; **bout du pied d'un E** (3 : R8495 inprisoned, R8495 R09, R8496 C09) |
| R07E | même lieu : le groupe « E + tiret » encadré ensemble | un seul signe (E) | **E** (les 6 autres E de R8495 : R09, there, Newport, R12, inprisoned, R15, entiers avec leur pied) ; **I** ⊥ (2 : inprisoned, Bridgis) |
| R14 | R8495 l. 21, R14 pos 1 (`d` gelé), avec son trait vers le signe suivant | « to » du clair : t lié au o | **t du clair suivi de o** (2 : R8492 l. 13 « to » ; R8495 l. 21 « too », même ligne) ; **d du chiffre** (2 : R8495 inprisoned sûr ; R11) |
| E14 | R8492 f. 88r l. 7, 2e lettre de « or » devant `L I` | pas un 7 ; r du clair ou Γ (penche r) | **r du clair** (3 : « door » et « more » l. 11 = « or » du clair ; « promised » l. 7) ; **7** (2 : E03 the, E15a divers) ; **Γ** (2 : E15c soldiers, E17 number) |
| E24b | R8492 l. 14, E24b dernier signe (⅃) | ⅃ = variante de E | **E** = toutes les occurrences de E des trois lettres sur cette planche, 15 exemples : R8492 E04, E14c, E22 ; R8496 C01, C02c, C06b ×2, C09, C10 ; R8495 R09, there, Newport, R12, inprisoned, R15 ; **I** ⊥ (2 : R8492 divers, in) |

Exclus des « toutes les occurrences de E » (avec raison) : R8492 E21 `{E|I}` ×2 (forme disputée E/I, c'est la question même) ; R8492 E20
(intelligens) : E traversé par un jambage du clair de la ligne au-dessus, forme illisible seule ; R8495 R07 (cible) ; R8490 (autres folios,
hors du jeu d'images de cette planche). Aucun autre ⅃ connu dans les quatre lettres.
R07 : le point « · » avant E n'est pas questionné (un signe par question). R07E n'a pas d'option « E + B » : « aucune / autre forme » la couvre.

## Contrôles cachés (2), présentés comme les cibles et mêlés à elles (proportion des planches précédentes : 3/11 = 27 % ; ici 2/7 = 29 %)
- K1 = R8495 l. 21, t du clair de « there » (formes t du clair / d du chiffre, attendu **t**).
- K2 = R8495 R10 *there* (sûr, clé gelée), le 7 (formes r du clair / 7 / Γ, attendu **7**).
Aucun contrôle n'est un exemple d'option (garde-fou).
**Seuil** : 2 contrôles manqués → planche non utilisée (aucune modification) ; 1 manqué → seules les réponses qui CONFIRMENT la lecture
gelée actuelle comptent (R07P B, R14 d, E14 r ; E24b reste `{I|E}` ; rien ne passe à {letters}) ; 2/2 → planche utilisée en entier.

## Effets écrits d'avance (une réponse = la forme choisie ; les remarques sont des notes, jamais une valeur)
« impossible à distinguer », « illisible », « pas un signe » = indécis, sauf mention.
1. **R07 (R07P + R07E)**
   - R07P = bout du pied d'un E **ET** R07E = E → Fable confirmé : R07 se lit `L 7 A n · E V A` = l e t t · e r s → **{letters}** probable
     (n = t dérivée B ; point non valué) → **R8495 12/38 → 13/38 = 34 %** ; verdict PR #1140 R07 : **lui** (prabal) ; note Daniel possible.
   - R07P = B (quelle que soit R07E) → **nous** (B est un signe) ; R07 reste ‹irrésolu› ; R8495 12/38 = 32 %.
   - R07P « pas un signe » ET R07E = E → même effet que le premier cas (le tiret n'est pas un signe à part).
   - Tout autre cas (dont R07P pied mais R07E = I ou « aucune / autre ») → **indécidable** ; R07 reste ‹irrésolu› ; rien à Daniel sur R07.
2. **R14** : t du clair → verdict **lui** (« to » du clair) ; le mot chiffré devient `A n N L I {+|X}`, toujours ‹irrésolu› (aucun mot connu) :
   compte inchangé. d → **nous** ; indécis → indécidable. Aucun effet sur le compte dans tous les cas.
3. **E14** : r du clair → **nous** (« or » du clair, déjà dans la transcription gelée) ; R8492 inchangé 20/55.
   7 → **lui** : `O 7 L I u 7 V` = **deliver** (O = d A, 7 = e) : [deliver] restitué → sûr → **R8492 21/55 = 38 %**.
   Γ → chiffré aussi : `O Γ L I u 7 V` = {deliver} probable (Γ = e, B) → **R8492 21/55 = 38 %** ; verdict : ni nous ni prabal (forme Γ).
   Indécis → indécidable.
4. **E24b** : E → ⅃ = variante de E (force B) ; verdict E24 **lui** (prabal lisait E) ; {France} reste probable (v = a) ; R8492 inchangé.
   I → **nous** ({I|E} tranché I) ; {France} reste probable (une forme seule ne déclasse pas un mot lu par le sens) ; R8492 inchangé.
   Indécis → indécidable.
5. Bilan possible : R8495 au mieux 13/38 = 34 % ; R8492 au mieux 21/55 = 38 % ; R8496 inchangé (26/32 = 81 %). **Toutes les lettres restent
   *read in part*** (< 95 %), quelle que soit la réponse.
6. Les transcriptions gelées ne sont jamais modifiées ; les résultats vont dans un addendum daté, haché (`ADDENDUM-PLANCHE-FABLE-0212.md`).
   Rien n'est dit à Daniel avant ce dépouillement.

7 questions (5 cibles + 2 contrôles). Une cible indécoupable ou une boîte fautive est corrigée en v2 AVANT toute réponse, notée ici et rehachée.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; 5 cibles et 2 contrôles découpables. Effets écrits d'avance et seuil **inchangés**.
- **K1 changé** : le t du clair de « there » (R8495 l. 21) est une ligature th en forme de c/ℓ, contrôle trop faible → remplacé par le t de
  « to » du clair, R8495 l. 11 (« are returned to Dunkergh »), formes t du clair / d du chiffre, attendu **t**. Un trait pâle du clair de la
  ligne au-dessus passe dans le cadre (noté).
- Exemple retiré : r du clair de « more » (R8492 l. 11 : segmentation r/e douteuse) → r du clair = 2 exemples (« door », « promised »).
- Exemple remplacé : I ⊥ de Bridgis (R8495 : boîte coupait la hampe, traversée par la queue du V) → I de *with* (R8496 C02a, même main).
- Boîte recalée : E24b ⅃ (le bord du 8 voisin entrait dans le cadre) → [3002, 2662, 3070, 2752].
- Remarque notée d'avance : dans R8495, le E de C09 (R8496) et ceux de R13, R09 finissent par un empâtement sombre, ce que montre l'option
  « bout du pied d'un E » ; les B sont 3 à 4 fois plus longs. La réponse reste celle de Brice ; aucun effet n'est ajouté.
- Spécification : `spec-v2.json` (scripts/make_spec.py modifié) ; hachés dans `REGLE-SELECTION-v2.sha256` (+ .tsq/.tsr freetsa).
  7 questions (5 cibles + 2 contrôles).
