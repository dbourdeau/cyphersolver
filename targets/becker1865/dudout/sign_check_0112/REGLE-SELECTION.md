# Planche darmstadt-0112 — relecture aveugle de trois signes t/T (règle écrite et hachée AVANT les vignettes)
Brice Dudout with Claude, 2026-12-01. Source : Stadtarchiv Darmstadt 45/57 Nr. 23 (statuts d'un club d'écolières, 1865), recto,
photo de Werner Neidhardt (HfV) reçue le 30/11. 🔴 Images privées (usage non confirmé par W. Neidhardt) : vignettes seulement dans
`_planches-serve/darmstadt-0112/` (réseau local) et sur SPOF_2 ; jamais publiées (garde-fou de check-public).
Noyau : planche_core.py copié de montpellier-h258/terlon-1670/planche-0112 (contexte non flouté, marges nettes 1/2 px) ; textes
« chiffre » → « signe ». Spécification : `spec.json`, hachée avec ce fichier (REGLE-SELECTION.sha256). Correspondance : SPOF_2
`darmstadt-becker-1865/planche-0112/prive/cle-PRIVEE-darmstadt-0112.json`, jamais chargée dans la page.

## Enjeu
FICHE-LECTURE.md : 100 mots sûrs sur 106 (94,3 %), 5 {probables}. Trois d'entre eux viennent d'un seul signe t / T arbitré dans la
transcription gelée : {leicht} (R02), {untereinander} (R05), {großes} (R07). Le README de Daniel compte les probables comme trous :
PR #1108 classée « read in part » (read_share 0,943). Si les trois signes sont relus dans le sens attendu : 103/106 = 97,2 % de mots
sûrs → la cible peut être proposée en « read » (décision de Brice, puis de l'autre mainteneur ; rien n'est envoyé par cette planche).

## Règle de sélection
Retenus : les trois signes t/T de la fiche (§ Probables 1-3), un signe par question. Écartés : {als} (V04, « r » net à l'image,
faute de plume) et {Auguste} (V17, triangle net) : la forme n'est pas en doute ; [er(s)cheinen] : signe absent.
Options : formes de la MÊME main, sur le recto, jamais une cible : t (une barre ; R03 comp. 53, 56, 59), T (deux barres / barre
longue ; R03 comp. 52, 57 ; R01 comp. 3), l bouclé (distracteur ; atlas R17, R58). L'exemple d'atlas « t » R18 est la cible D1 :
il n'est PAS repris. Options texte du noyau ; remarque libre.
Contrôles cachés (3), sens certain : K1 1er signe du titre (S de « Statuten » → t), K2 « tTr » de R03 (t de « streng » → T),
K3 « l » de « Oool » R04 (→ l).

| code | lieu | transcription gelée | sens attendu |
|---|---|---|---|
| D1 | R02, dernier signe de « l+t » | t (= s → « leichs ») | T (= t → « leicht ») |
| D2 | R05, « t » de « Ooot.r » | t (= s → « unser ») | T (= t → « unter ») |
| D3 | R07, « T » de « 8rcT6.t » | T (= t → « grotzes ») | t (= s → « groszes ») |

## Dépouillement (fixé avant toute réponse)
1. Contrôles : 2 manqués ou plus → planche non utilisée ; 1 manqué → seules les réponses qui CONFIRMENT la transcription gelée comptent
   (donc aucune ne fait passer un probable en sûr).
2. « forme t / T » fixe le signe ; « impossible à distinguer » / « illisible » → le mot reste {probable} ; « aucune / autre » → note.
3. Effets : chaque cible lue dans le sens attendu → transcription v2 (hors gel ; le gel et la mesure du 30/11 restent intacts), le mot
   passe de {probable} à sûr. Les trois → 103/106 = 97,2 % → proposition de reclassement « read » sur #1108 (texte préparé, NON posté).
   Une cible confirmée comme transcrite → le mot reste {probable} (faute de plume de la scriptrice, plus de transcription).
4. Les remarques sont des notes. Une seule mesure : pas de seconde planche sur les mêmes cibles.

Graines : ordre des questions 1865121, ordre des options 1865122.

## v2 (01/12/2026, avant toute réponse, après contrôle à l'œil de la planche-contact v1 — rien n'a été montré)
- Exemples T (R03 comp. 52, 57) recadrés sans la virgule qui les suit ; contrôle K3 remplacé par l'« l » de R03 (atlas R58), sans
  virgule ; l'exemple R58 remplacé par l'« l » de R08 (comp. 200 ; celui de R10 touche le « o » suivant). Cibles et règle inchangées. `spec-v2.json`, REGLE-SELECTION-v2.sha256.
