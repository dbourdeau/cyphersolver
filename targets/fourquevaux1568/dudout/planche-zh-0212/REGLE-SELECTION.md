# Planche fourquevaux-zh-0212 — relecture aveugle SIGNE PAR SIGNE (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout (accord du 02/12 : « oui pour les cinq »).
Pièce : mémoire chiffré de Charles IX pour Philippe II (Fourquevaux, janv. 1568), château de Pau P.67.52.7.1-2.
Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan.
Sources lues : `../RESULTAT-v2.md`, `../FICHE-LECTURE-v3.md`, `../KEY-v2.json`, `../ADDENDUM-PREREG-v2.md`, `../HANDOFF.md`,
`../transcription/RELEVE-V2.txt`, `SIGNES-V2.md`, `RELEVE-V2-NOTES.md`, `../MOTS-POSTHOC-v2.txt`, PR #1171 (lecture seule).
**Aucun fichier gelé n'est modifié** (RELEVE-V2, KEY-v2, REF-V2, RESULTAT-v2, FICHE-v3).
Modèle : `riksarkivet-gaii-2026-11-13/grubbe-0212/planche-0212/` (copié), lui-même copié de `cobham-1588/planche-0212/`.
🔴 Images du château de Pau : privées. Vignettes seulement dans `_planches-serve/fourquevaux-zh-0212/` (réseau local) et sur SPOF_2 ; jamais dans un dépôt.
Noyau : `scripts/planche_core.py`, copie TELLE QUELLE (sha256 6071fb5c…7529, non modifié). Spécification : `spec.json` (`scripts/make_spec.py`).
Effets : `scripts/effets_zh.py` (recompte de lecture, pas une mesure). Le tout haché dans `REGLE-SELECTION.sha256`.
Correspondance réponse → forme : SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/planches-prive/fourquevaux-zh-0212/cle-PRIVEE-fourquevaux-zh-0212.json`, jamais chargée dans la page.

## Ce n'est PAS une nouvelle mesure
La mesure v2 (accord 0,874, RÉUSSITE) est **dépensée** ; elle n'est ni refaite ni corrigée. La planche ne porte que sur des **étiquettes du relevé**
(forme Z ou forme Zh). Seule la **lecture par le sens** (descriptif post-hoc, `tools/mots_posthoc_v2.py`, à l'identique) est recomptée.

## Présentation (consigne de Brice)
Un signe par question : la ligne (voisins visibles, cadre rouge) puis le signe isolé agrandi (le reste flouté). Ni glose, ni clair, ni valeur.
Options = FORMES de la même main, prises dans des mots sûrs, jamais une cible ni un contrôle (garde-fou de chevauchement dans make_spec.py) :
- **Z** (u/v) : P2-L03 n°12 « ueritablement », P2-L07 n°13 « iour », P2-L11 n°18 « uiure » (vue 152255, comme les cibles) ;
- **Zh** (ff) : P1-L13 n°6 « offencé », P1-L16 n°31 « affaires », P1-L16 n°46 « affin » (vue 152544 : page 1, même main ; aucun Zh sûr en p. 2
  hors de K1). Écart déclaré : les exemples Zh viennent d'une autre vue (page 1), de taille d'image un peu plus grande.
Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ; pas un signe (tache, trait) ; remarque libre.
Vues -bis (mieux éclairées) seulement. Graines : questions 20261209, options 20261210. Numérotation = rang du signe dans RELEVE-V2 (« / » exclu).

## Base
Portion de test fixée d'avance (p. 1 L31 → p. 2 L36) : 419 mots, 25 ‹manqués› → **lus par le sens 394/419 = 94,0 %**.
95 % demande **399/419** (≤ 20 manqués). Le relevé porte 40 `Zh` en P2-L18..L36 (contre 2 en P2-L01..L17) : c'est la dérive à vérifier.

## Cibles (17)
Règle de choix (mécanique, sur RELEVE-V2) : parmi les 40 `Zh` de P2-L18+,
1. les **deux seules** positions dont la correction change la catégorie d'un mot (calcul `effets_zh.py`, position par position) :
   **B23** = P2-L23 n°30 (Z → un ‹manqué› devient lu) ; **B30** = P2-L30 n°21 (Z → un mot lu devient ‹manqué›) ;
2. puis le **premier `Zh` de chaque ligne** de L19 à L35, hors L23 et L30 (déjà prises) : 15 positions (A19…A35 ; L18 n'a pas de Zh ; L36 laissée,
   plafond de 20 questions). Lieux exacts dans spec.json.

## Contrôles cachés (3), présentés comme les cibles, mêlés à elles
K1 = P2-L04 n°7, Zh de « affection » (attendu **Zh**) ; K2 = P2-L05 n°15, Z de « partout » (attendu **Z**) ; K3 = P2-L13 n°2, Z de « dune » (attendu **Z**).
Seuil : **2 contrôles manqués ou plus → planche non utilisée** ; **1 manqué → seules les réponses qui CONFIRMENT l'étiquette actuelle (Zh) comptent**
(donc aucune correction).

## Effets écrits d'avance (une réponse = la forme choisie ; remarques = notes, jamais une valeur)
« impossible à distinguer », « illisible », « aucune / autre forme », « pas un signe » = indécis → étiquette actuelle gardée.
1. Réponse **Z** → l'étiquette devient `Z` (u/v) dans un **addendum** daté et haché (RELEVE-V2 reste gelé) ; réponse **Zh** → dérive non confirmée à cette place.
   Les `Zh` de P2-L18+ non mis en question restent `Zh` (on ne généralise pas ; au plus, une note « dérive confirmée sur n/15 lignes »).
2. Recompte de la lecture (`effets_zh.py`, mots_posthoc_v2 à l'identique, mêmes 419 mots) :
   | réponses | manqués | lus par le sens |
   |---|---|---|
   | aucune correction (pire des cas « neutres ») | 25 | 394/419 = 94,0 % |
   | B23 seul = Z | 24 | 395/419 = **94,3 %** |
   | les 17 = Z | 25 | 394/419 = 94,0 % |
   | les 17 = Z sauf B30 (**meilleur cas**) | 24 | **395/419 = 94,3 %** |
   | B30 seul = Z, ou les 17 = Z sauf B23 (**pire cas**) | 26 | **393/419 = 93,8 %** |
   Pour mémoire, corriger les **40** `Zh` de P2-L18+ donne 25 manqués (94,0 %).
3. **Réponse à la question de Brice : NON.** Avec la seule correction d'étiquette, la portion de test reste entre **93,8 % et 94,3 %** ;
   **95 % (399/419) n'est atteint dans aucun cas.** Les autres manqués de fin de p. 2 ne viennent pas de Z/Zh (codes du nomenclateur absents de
   l'entraînement : « que », « sa majesté », « ce », « aux »… ; et un `Ib` (= f) là où le sens attend *i*, ex. « qfofilz » = « quoi ilz », piste hors planche).
   Fourquevaux reste *read in part* au sens de la règle des 95 % sur la portion pré-enregistrée entière (ce que dit déjà la PR #1171).
4. Les fichiers gelés ne sont jamais modifiés ; résultats dans `ADDENDUM-PLANCHE-ZH-0212.md` (dans pau-fourquevaux-1568/), daté et haché.
5. **Une seule mesure** : aucune seconde planche sur ces positions, quelle que soit la réponse.

20 questions (17 cibles + 3 contrôles). Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; les 17 cibles et 3 contrôles sont découpables. Cibles, contrôles, formes, effets et seuils inchangés.
- Boîtes recalées : B30 et A33 (la v1 tombait à côté du signe), A34 et A35 (signe coupé), A20 (sans le point ni la queue du aV), A28 (sans le aʒ suivant).
  A21 et A26 gardent dans le cadre la fin du trait du ꝏ précédent (qui touche le signe) ; l'exemple Z de P2-L03 touche le cl précédent : laissés tels.
- Spécification : `spec-v2.json` (make_spec.py et make_planche.py modifiés) ; hachés dans REGLE-SELECTION-v2.sha256. 20 questions (17 cibles + 3 contrôles).
