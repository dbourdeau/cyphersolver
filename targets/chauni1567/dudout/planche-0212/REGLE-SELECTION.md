# Planche chauni-0212 — relecture aveugle SIGNE PAR SIGNE (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout (accord du 02/12 : « oui pour les cinq »).
Pièce : rapport de l'informateur « Chauni », sept. 1567, château de Pau P.65.27.1.
Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan.
Sources lues : `../FICHE-LECTURE-v3.md` (et v2, v1), `../HANDOFF.md`, `../transcription/ADDENDUM-BIS-v1.md`, `RELEVE.txt`, `RELEVE-BIS-v1.txt`,
`SIGNES.md`, `../KEY-v1.json`, `../../pau-fourquevaux-1568/KEY-v2.json` (clé de famille validée), PR #1171 (lecture seule).
**Aucun fichier gelé n'est modifié** (RELEVE, RELEVE-BIS, ADDENDUM-BIS, KEY-v1, FICHE-v3).
Modèle : `riksarkivet-gaii-2026-11-13/grubbe-0212/planche-0212/` (copié), lui-même copié de `cobham-1588/planche-0212/`.
🔴 Images du château de Pau : privées. Vignettes seulement dans `_planches-serve/chauni-0212/` (réseau local) et sur SPOF_2 ; jamais dans un dépôt.
Noyau : `scripts/planche_core.py`, copie TELLE QUELLE (sha256 6071fb5c…7529, non modifié). Spécification : `spec.json` (`scripts/make_spec.py`),
hachée avec ce fichier et les scripts dans `REGLE-SELECTION.sha256`. Correspondance réponse → forme : SPOF_2
`Archives-Veille-cyber/dechiffrements-europe/planches-prive/chauni-0212/cle-PRIVEE-chauni-0212.json`, jamais chargée dans la page.

## Présentation (consigne de Brice)
Un signe par question : la ligne (voisins visibles, cadre rouge) puis le signe isolé agrandi (le reste flouté). Ni glose, ni clair, ni valeur.
**Clair exclu du cadre** : T1 (R28 n°1) suit le mot clair « qui » et T4 (V02 n°1) est entre deux mots clairs : leur cadre de contexte est
serré pour ne montrer aucun mot en clair (T4 : le signe presque seul).
Options = FORMES de la même main, prises dans des mots sûrs ou {probables} établis (FICHE-v3), jamais une cible ni un contrôle (garde-fou dans make_spec.py) :
Q (ꝙ) : R34 n°43 « {Lors} dist », V13 n°2 « que {leurs} » (écart déclaré : Q n'a pas d'exemple dans un mot *sûr* ; ce sont les deux Q nets) ;
8 : R39 n°22 « medecine » ; XX : R39 n°38 « puisse » ; oo : R34 n°19 « longuement » ; inf (∞ couché) : R35 n°20 « boyre » (seul exemple net) ;
ow (boucle couchée ᘐ) : V09 n°1 « Bruxelles » (seul exemple sûr) ; w : R39 n°21 « medecine », R34 n°23 « longuement ».
Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ; pas un signe (tache, trait) ; remarque libre.
Vues -bis seulement (151534 recto ; 151546, 151554 verso). Graines : questions 20261211, options 20261212. Rang = rang dans RELEVE.txt (« / » et clair exclus).

## Base
FICHE-LECTURE-v3 : ≈ 280 mots chiffrés, ≈ 28 ‹irrésolus› → **lus par le sens ≈ 252/280 = 90,0 %**. 95 % demande **266/280**.

## Cibles (4) : un signe décide d'un mot
| code | position | lecture actuelle | ce que la forme décide |
|---|---|---|---|
| T1 | R28 n°1 (relevé `8?`, relecture -bis `Q`) | {Lors} le plus jeune… | Q → {Lors} confirmé ; 8 ou XX → « c… » : {Lors} perdu |
| T2 | R31 n°28 (`oo`) | « l'on me deust ‹orus le ruif› tout à l'heure » | inf ou ow (= b dans la famille) → « b r u s l e r u i f » = **« brusler vif »** |
| T3 | R34 n°5 (relevé `ow`, relecture -bis `w`) | « demanda ‹pour rail ei› cela porter » | ow ou inf (= b) → « pourra il **bi**[en] cela porter » |
| T4 | V02 n°1 (`XX?`, grand signe « XL ») | « ‹?› le vieil luy dist » | Q → « **{Lors}** le vieil luy dist » (comme R28, R34) |

### Écartés (avec raison) — positions demandées où AUCUN signe seul ne décide d'un mot
- R28 ‹uc› (m 8) : deux signes ; aucune forme de m ou de 8 ne donne un mot. R28 n°29 (`t`) : « y estre » ou « estre », lecture inchangée.
- R29 ‹en oi› : le ꝏ (n°8) lu `oo o` à la relecture -bis ; aucune valeur (o, a, b) ne donne un mot. ‹ou d ron ira› (« où l'on ira » ?) : il faudrait
  changer deux signes (n°22 et n°23). R29 n°19 `z?` : « partout » déjà lu quel que soit le signe.
- R34 n°7 `Zb` (Ƶ, forme unique) : aucune forme à proposer ; il complète « bi[en] » si T3 = b, note seulement.
- V01 ‹out› (oo m ZZ), V03 (ZZ oob? fx ZZ / 8b? w) : aucune substitution d'un seul signe ne donne un mot.
- V04 ‹pase› : `XX` = ss dans la famille → « passe » ; question de valeur, pas de forme. V05 : rien de douteux.
- V06 `k?` (début de ligne, peut-être une lettre claire) : le mot dépend du clair voisin, pas de la forme.
- V07 ‹Q ff›e : `ff` est unique (aucune forme de comparaison) ; `XX?`/Q n°6 seul ne donne pas de mot.
- V12 ‹ei ne s› ‹caurons› : le 1er signe `3?` vaut e qu'il soit `3` ou `a3` (même valeur) ; « ei » pour « ie » est la même inversion que
  « deiu » = {Dieu} (R31) : question de sens, pas de forme. « sçaurois » (t = y) ne dépend d'aucun signe douteux.

## Contrôles cachés (3), présentés comme les cibles, mêlés à elles
K1 = R33 n°8, 8 de « executee » (formes Q / 8 / XX, attendu **8**) ; K2 = R39 n°10, oo de « moys » (formes oo / inf / ow, attendu **oo**) ;
K3 = R35 n°2, w de « ieune » (formes w / inf / ow, attendu **w**).
Seuil : **2 contrôles manqués ou plus → planche non utilisée** ; **1 manqué → seules les réponses qui CONFIRMENT la lecture actuelle comptent**
(T1 Q, T2 oo, T3 w, T4 XX) : aucun mot gagné.

## Effets écrits d'avance (une réponse = la forme choisie ; remarques = notes, jamais une valeur)
« impossible à distinguer », « illisible », « aucune / autre forme », « pas un signe » = indécis → lecture actuelle gardée.
1. T1 : Q → inchangé (déjà compté lu) ; **8 ou XX → −1** ({Lors} redevient ‹irrésolu›).
2. T2 : inf ou ow → ‹orus› et ‹ruif› lus « brusler vif » : **+2** ; oo → inchangé.
3. T3 : ow ou inf → ‹ei› lu « bi[en] » : **+1** ; w → inchangé.
4. T4 : Q → ‹?› lu « {Lors} » : **+1** ; 8 ou XX → inchangé.
5. **Meilleur cas : 252 + 4 = 256/280 ≈ 91,4 %.** **Pire cas : 252 − 1 = 251/280 ≈ 89,6 %.** (Base ≈ 90,0 % ; décompte approché comme la FICHE.)
   **Le seuil de 95 % (266/280) n'est atteint dans aucun cas** : la pièce reste *read in part* (ce que dit déjà la PR #1171).
6. KEY-v1 et les fichiers gelés ne sont jamais modifiés ; résultats dans un addendum daté et haché (`ADDENDUM-PLANCHE-0212.md` dans pau-chauni-1567/).
7. **Une seule mesure** : aucune seconde planche sur ces positions, quelle que soit la réponse.

7 questions (4 cibles + 3 contrôles). Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; 4 cibles et 3 contrôles découpables. Cibles, contrôles, formes, effets et seuils inchangés.
- Boîtes recalées : forme Q de V13 n°2 (la v1 montrait la barre du signe précédent), forme ow de V09 n°1 (coupée), T3 (sans le o suivant),
  T4 (boucle droite coupée ; cadre de contexte élargi à droite, sans atteindre le mot clair suivant).
- Spécification : `spec-v2.json` (make_spec.py et make_planche.py modifiés) ; hachés dans REGLE-SELECTION-v2.sha256. 7 questions (4 cibles + 3 contrôles).
