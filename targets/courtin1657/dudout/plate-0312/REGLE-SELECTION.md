# Planche courtin-0312 — relecture aveugle des signes douteux de la lettre chiffrée de Courtin (règle écrite et hachée AVANT les vignettes)
Brice Dudout with Claude, 2026-12-02 (pour le 03/12). Source : Riksarkivet SE/RA/2105/I/A/11/14 (R0003500), lettre de Courtin à
Charles X Gustave, Paris, 29 juin 1657, vues 068 d. → 070 g. Transcription gelée `transcription/T-C1657.txt` (ebe64839…f1ff) ;
passes aveugles T-A.txt, T-B.txt ; clé `measure/KEY-A-1657.json` (3113f2a2…357b, NON modifiée par cette planche).
🔴 Images privées (Riksarkivet, usage d'étude) : vignettes seulement dans `_planches-serve/courtin-0312/` (réseau local) et sur SPOF_2 ;
jamais ailleurs. Rien n'est publiable du fait de cette planche : la clé reste « non validée » (mesure pré-enregistrée FAIL) quoi qu'il arrive.
Noyau : scripts/planche_core.py, copie TELLE QUELLE de montpellier-h258/terlon-1670/planche-0212/scripts/planche_core.py
(sha256 6071fb5c…7529 ; contexte = cadre explicite non flouté choisi pour ne montrer aucun mot en clair ; vignette isolée masquée hors du
signe ; équilibre v2 des places). Spécification : `spec.json` (scripts/make_spec.py), hachée avec ce fichier et les scripts dans
REGLE-SELECTION.sha256. Correspondance réponse → valeur : SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/courtin-1657/planche-0312/prive/cle-PRIVEE-courtin-0312.json`,
jamais chargée dans la page.

## Enjeu
Décision de Brice du 02/12 : une planche de relecture avant la PR. Elle porte (a) sur les 3 mots douteux de la FICHE-LECTURE (213/216) et
(b) sur les signes de la transcription aveugle dont la lecture est douteuse ET qui changent une unité (chiffre 1/7, ou signe suscrit
tréma / barre / circonflexe / absent). Notation : « : » tréma, « - » barre, « ^ » circonflexe, « " » double trait.

## Règle de sélection
Retenue : toute unité où (i) les passes T-A et T-B divergent sur un chiffre ou un signe suscrit, ou (ii) une passe marque « ? » sur
l'unité, ou (iii) le signe porte l'un des mots douteux ou {probables} de la FICHE ; plus les 74 avec tréma (« 74:* » dans les deux passes)
parce que 74 nu = {Roys} dépend de leur distinction. Un seul signe encadré par question (chiffre douteux, ou signe suscrit).
Écartés, avec la raison :
- les deux « ‹19›s » (v069g.L16, v069d.L7) : vérifiés à l'œil en pleine résolution, « 19 » est net dans les deux occurrences (1 sans crochet,
  9 net, aucun signe suscrit) ; le doute porte sur la VALEUR d'une unité qui n'apparaît nulle part ailleurs, pas sur un signe : une planche
  de formes ne peut rien y changer ;
- dans « ‹78̄ 58̈ 5̈ 86› » : 78̄ (7 à crochet net, 8 net, barre nette) et 5̈ (tréma net) ne sont pas douteux ; seuls le signe sur 58 et le signe
  sur 86 (passes divergentes) sont pris (M1, M2). Le mot reste irrésolu quoi qu'il arrive (78̄ est une unité unique) ;
- les doutes de SEGMENTATION, qui ne portent pas sur un signe : v068d.L1 « 7 59: » / « 75 9: », v069d.L16 « 8 4: » / « 84: »,
  v069g.L11 « 42 » / « 4 » ;
- les « * » seuls (marque sans définition écrite dans le dossier), sauf 74:* (ci-dessus) et 60:* (v068d.L1, aussi « ? » en T-A) ;
- {personne} (47 34^) : circonflexe net, aucune passe ne doute ; {guerre} (95) et {ga}/{gardes} (97) : nombres nets sans signe ; seul le trait
  sur le « 8- » qui suit 97 est douteux (E1).
Une cible indécoupable (pli, tache, signe enchevêtré) est retirée avant toute réponse et notée ici en v2.

Options : formes de la MÊME main, 3 exemples chacune, hors cibles, valeur confirmée par un mot sûr (ancrages de la FICHE) :
- chiffres : F1 (1 de « 41 » ×3), F7 (7 de « 79- », « 76- », « 7 ») ;
- signes suscrits : ST tréma (5:, 44:, 68:), SB barre (9-, 58-, 92-), SC circonflexe (34^, 11^, 10^ — les trois seuls de la lettre) ;
- traits en bout de ligne contre la reliure : SB, ST et SF = fin d'un trait de remplissage de ligne en clair (même main, même bord).
Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ; pas un signe (tache, trait) ; remarque libre.
Contrôles cachés (3), présentés comme les autres, sens certain (« Duquesne », « d'armer ») : K1 = tréma de 44: (v069d.L5) ; K2 = barre de 9-
(v069d.L19) ; K3 = 2e 7 de « 77- » (v069g.L13).

| code | lieu | lecture T-C | ce que change la réponse |
|---|---|---|---|
| D1 | v069g.L4, chiffre de « 1- » | 1 | 7 → unité 7- (hors clé) : le k final de « Dannemarck » tombe (« Dannemarc » + unité inconnue) |
| D2 | v069g.L5, 2e chiffre de « 67: » | 7 | 1 → 61: (ro) : « sans » perd son appui, devient {probable} |
| D3 | v069g.L9, 1er chiffre de « 71: » | 7 | 1 → 11: (hors clé) : « surprendre » garde le sens, « su » devient {probable} |
| D4 | v069g.L10, 1er chiffre de « 71: » | 7 | 1 → 11: : « Sund » (1re occ.) devient {probable} |
| M1 | v069d.L8, signe sur 58 (mot irrésolu) | tréma | aucun signe → 58 (do) ; la suite d'unités du mot irrésolu est fixée en conséquence |
| M2 | v069d.L8, signe sur 86 (mot irrésolu) | aucun | tréma → 86: (te) ; la suite d'unités du mot irrésolu est fixée en conséquence |
| S1 | v070g.L2, signe sur 56: {rupture} | tréma | aucun signe → 56 (de) : {rupture} tombe à ‹irrésolu› ; tréma → unité distincte confirmée |
| S2 | v070g.L2, zone au-dessus de 74 {Roys} | aucun | tréma → 74: (le) : {Roys} tombe à ‹irrésolu› ; « pas un signe » / « aucune » → 74 nu confirmé |
| S3, S4 | v069d.L12, v070g.L8 : signe sur 74: | tréma | aucun signe → 74 nu à ces places : conflit avec « le » noté, {Roys} affaibli |
| S5 | v070g.L9, signe sur le 2e 7 de « 7 7: » | tréma | tréma → 7: (x de la clé) ; « aucune / autre » → 7" unité distincte (le [d] de « a[d]resse » reste restitué) ; barre → 7- (hors clé) |
| S6, S7 | v070g.L5, L6 : signe sur 58: | tréma | aucun signe → 58 (do) à cette place (portion B, lecture après mesure) |
| S8 | v069d.L18, signe sur 8: | tréma | aucun signe → 8 (e) : « ayt » devient {probable} |
| S9 | v068d.L1, signe sur 60: | tréma | aucun signe → 60 (hors clé) : « marine » devient {probable} |
| E1 | v069g.L12, trait sur 8- après 97 | barre | SF / aucun → 8 (e) : {gardes} affaibli |
| E2, E3 | v069g.L7, L9 : trait sur le 9- final | barre | SF / aucun → 9 (f) : « quelques », « Danois » gardent le sens, la finale devient {probable} |
| E4 | v069g.L10, trait sur le 59- final | barre | SF / aucun → 59 (du) : « brusler » garde le sens, « le » devient {probable} |

## Dépouillement (fixé avant toute réponse)
1. Contrôles d'abord : 2 manqués ou plus → planche non utilisée. 1 manqué → seules les réponses qui CONFIRMENT la lecture T-C comptent
   (aucune correction).
2. « forme X » fixe la forme X ; « impossible à distinguer » / « illisible » → reste douteux ; « aucune / autre forme » et « pas un signe » →
   « pas de signe de ces formes » (pour un signe suscrit : nombre sans signe, sauf S5 où « aucune / autre » = 7" distinct) ; les remarques
   sont des notes, jamais une valeur.
3. Effets écrits d'avance (T-C1657.txt et la clé gelée ne sont jamais modifiés ; les corrections vont dans `transcription/T-C1657-v2.txt`
   et dans la FICHE-LECTURE, section « planche courtin-0312 ») : ceux du tableau ci-dessus, cible par cible.
   Compte des 95 % refait sur la lecture corrigée : chaque mot dont une unité passe à « hors clé » ou à une autre valeur incompatible avec le
   sens devient {probable} (lu par le sens) ou ‹irrésolu› (si plus rien ne le porte : S1, S2 seulement, écrits d'avance).
   Seuil global : si 4 cibles ou plus contredisent la lecture T-C, la transcription arbitrée est déclarée « à revoir » sur v069–v070 avant la PR.
4. Une seule mesure : pas de seconde planche sur ces cibles. La clé reste non validée (pas de portion neuve).

Graines : ordre des questions 1657312, ordre des options 1657313.
22 questions (19 cibles + 3 contrôles).

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des 22 vignettes de la v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée : les 19 signes sont découpables. S2 (zone au-dessus de 74) est vide à l'œil : question gardée telle quelle (réponse
  attendue si la lecture est juste : « pas un signe » ou « aucune / autre forme »).
- E2, E3 : boîtes resserrées en bas pour exclure le haut du 9 voisin (le bas du trait de E3 touche le 9 : inévitable). S5 : contexte agrandi
  vers le bas pour montrer le 7 entier.
- Remarque notée d'avance : les trois exemples SF (fins de traits de remplissage contre la reliure) ont le fond grisé de la reliure, comme
  les cibles E1–E4 ; les exemples SB sont sur fond blanc. Biais possible vers SF sur E1–E4 : une réponse SF sur E1–E4 n'est comptée comme
  « sans barre » que si la remarque ne dit pas l'inverse ; sinon E reste douteux.
- Spécification : `spec-v2.json` (scripts/make_spec.py modifié en conséquence) ; hachés dans REGLE-SELECTION-v2.sha256. 22 questions
  (19 cibles + 3 contrôles). Dépouillement inchangé.
