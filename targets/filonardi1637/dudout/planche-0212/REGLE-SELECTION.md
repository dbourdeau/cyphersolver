# Planche carpentras-ms437-0212 — relecture aveugle CHIFFRE PAR CHIFFRE (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout (demande de l'orchestrateur : « planche Brice » prévue par
RESULTAT-fable-avance-0212.md ; Brice 02/12 nuit : « on attend le retour de fable et planche et on pousse après »).
Dossier `carpentras-inguimbertine`. Sources lues : `HANDOFF.md`, `RESULTAT-fable-avance-0212.md`, rapport Fable
`PISTES-AUTO/fable-api/lots/carpentras-lp0212/out/20261202-215802/RAPPORT.md` (tableau des points de dérive),
`ms437/construction-f174/T_f174r.txt` (agent T), `ms437/holdout-f188/E_f188r.txt` (agent E). **Aucun fichier gelé n'est modifié.**
Modèle copié : planche charles5-0212 (`campori-charles5/planche-0212/`). Noyau : `scripts/planche_core.py`, copie TELLE QUELLE
(sha256 6071fb5c…7529). Spécification : `spec.json` (`scripts/make_spec.py`), hachée avec ce fichier et les scripts dans
`REGLE-SELECTION.sha256`. Correspondance réponse → forme : SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/planches-prive/
carpentras-ms437-0212/cle-PRIVEE-carpentras-ms437-0212.json`, jamais chargée dans la page.

🔴 Images Inguimbertine (SBM-26-261) : PRIVÉES, formulaire de réutilisation non rempli. Vignettes seulement dans
`_planches-serve/carpentras-ms437-0212/planche.html` (serveur local 127.0.0.1:8831 déjà lancé) et sur SPOF_2 ; jamais dans un
dépôt, une PR, un mail ou le site. Vues : `Ms 437 fol 173v-174r.jpg` (174r = page droite) et `Ms 437 fol 187v-188r.jpg` (188r).
Aucune portion réservée en jeu : f. 174 = construction, f. 188 = holdout déjà mesuré (0,693, ÉCHEC) → toutes deux grillées.
Le système B (201r, 221r) n'est ni ouvert ni découpé.

## Présentation (consigne de Brice)
Un chiffre par question : la ligne (voisins visibles, cadre rouge) puis le chiffre isolé agrandi (le reste flouté). Ni clair, ni
valeur, ni glose. Cadres de contexte choisis sans mot en clair (le clair intercalé de 174r.03/04/10/11 et 188r.05/06/11/13 reste
hors cadre). Options = FORMES de chiffres de la même main, découpées dans 174r et 188r à des places où la lecture est sûre
(transcription et image concordent, chiffre net), jamais une cible ni un contrôle (garde-fou de chevauchement dans make_spec.py).
Deux exemples par forme. Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ; pas un signe
(tache, trait) ; remarque libre. Graines : questions 20261211, options 20261212.

## Formes proposées (exemples ; boîtes exactes dans spec.json)
| groupe | formes | exemples |
|---|---|---|
| G17 (14/41, 4 isolé) | 1 · 4 · 7 | 1 : 188r.10 « 0217 », 188r.02 « 5158 » ; 4 : 188r.10 « 6741 », 174r.01 « 0846 » ; 7 : 188r.10 « 6741 », 188r.02 « 6775 » (2ᵉ 7) |
| G5 (5 en trop) | 5 · 8 · 3 | 5 : 188r.02 « 5158 » (2ᵉ 5), 188r.08 « 0562 » ; 8 : 174r.01 « 4683 », 174r.04 « 0683 » ; 3 : 188r.02 « 0367 », 174r.04 « 1433 » |
| G6 (le 6 de « 6 2 ») | 6 (б) · 0 · 5 | б : 188r.10 « 4674 », 188r.02 « 0367 » (deux б devant 7, pas devant 2) ; 0 : 188r.08 « 4505 », 174r.05 « 1302 » ; 5 : comme G5 |

## Cibles (9) — positions = ligne + rang dans la transcription (T_f174r / E_f188r, 1er chiffre = rang 1, clair exclu)
| code | lieu | lecture actuelle | question (Fable) | formes |
|---|---|---|---|---|
| Q01 | 174r.01 rang 39 | 4 (de « 8334133 ») | 341 ou 314 = « Signor » : 41 lu pour 14 ? | G17 |
| Q02 | 174r.01 rang 40 | 1 (id.) | id. | G17 |
| Q03 | 174r.04 rang 55 | 1 (de « 8331433 ») | id., graphie inverse | G17 |
| Q04 | 174r.04 rang 56 | 4 (id.) | id. | G17 |
| Q05 | 188r.02 rang 45 | 5 (« 03 6 77 5 15 80 ») | « un 5 en trop après 77 = Re » | G5 |
| Q06 | 188r.10 rang 76 | 4 (« 17 4 74 18 934 70 18 ») | « un 4 isolé » | G17 |
| Q07 | 188r.12 rang 3 | 6 (« 95 62 05 », « sebene » attendu) | 62 = men, ou 6 nul + 2 ? | G6 |
| Q08 | 174r.05 rang 12 | 6 (« 0262 ») | id. | G6 |
| Q09 | 188r.08 rang 5 | 6 (« 0562 ») | id. | G6 |
Choix des passages « 6 2 » (décidé sans décodage, avant toute vignette) : 188r.12 rang 3 est le seul nommé par Fable sur ces deux
pages ; on ajoute le PREMIER « 62 » de 174r.05 et le premier de 188r.08 (lignes à plusieurs « 62 », prises dans l'ordre des
lignes sans regarder le clair). Les « 62 » de f. 92 et f. 87 cités par Fable (« espressa-62-te », « destra-62-te ») ne sont pas
pris : il faudrait les localiser par décodage, ce que la règle évite.
Rangs : Fable écrit « 174r.01 rang 38-44 » et « 174r.04 rang 53-59 » ; les rangs ci-dessus sont recomptés sur les transcriptions
gelées, et chaque chiffre a été repéré sur l'image (8 3 3 4 1 3 en 174r.01, 8 3 3 1 4 3 3 en 174r.04, à ×6).

## Contrôles cachés (4), présentés comme les cibles, mêlés à elles
K1 = 188r.10 « 0217 », le 7 (G17, attendu 7) ; K2 = 188r.10 « 7418 », le 1 (G17, attendu 1) ; K3 = 174r.01 « 4683 », le б devant 8
(G6, attendu 6) ; K4 = 188r.08 « 4505 », le 1er 5 (G5, attendu 5). Chiffres nets, même lecture transcription / image.
Seuil : **≥ 3/4 contrôles justes → planche utilisée ; ≤ 2/4 → planche non utilisée** (rien ne change).

## Effets écrits d'avance (une réponse = la forme choisie ; remarques = notes, jamais une valeur)
« impossible à distinguer », « illisible » = **indécis** : le chiffre garde sa lecture actuelle. « aucune / autre forme » = forme
propre (notée, sans valeur). « pas un signe » = le trait sort du chiffré. Les transcriptions T_f174r et E_f188r ne sont JAMAIS
modifiées : une T_f174r-v2 / E_f188r-v2 versionnée et hachée porte les changements, avec un addendum daté
(`ADDENDUM-PLANCHE-0212.md`).
1. **Q01-Q04 (Signor).**
   - Q01 = 4 et Q02 = 1 ET Q03 = 1 et Q04 = 4 : les deux graphies sont réelles. Le scribe a écrit 341 une fois et 314 l'autre ;
     la planche ne tranche pas quel code vaut « Signor » (l'autre est un lapsus du chiffreur) → 341/314 reste « à trancher » ;
     seule une lettre neuve du système A le fera.
   - Q01 = 1 et Q02 = 4 (174r.01 se lit « 8331433 ») : 174r.01 corrigé → 314 dans les deux lignes → « 314 = Signor » passe de
     « une lettre » à « deux occurrences concordantes » (proposition probable de la clé v3 ; non validée).
   - Q03 = 4 et Q04 = 1 (174r.04 se lit « 8334133 ») : symétrique → « 341 = Signor ».
   - Réponses mêlées ou indécises : rien ne change.
2. **Q05 (5 de 188r.02).** 5 → le chiffre est bien écrit : « 5 en trop » = faute ou nul du chiffreur, la transcription reste ;
   8 ou 3 → E_f188r-v2 corrige ce rang et le décodeur v3 relit « 77 x 15 » ; pas un signe → le 5 sort (fin de crochet du 7).
3. **Q06 (4 isolé de 188r.10).** 4 → le 4 isolé reste (nul ou faute) ; 1 ou 7 → correction de ce rang en E_f188r-v2 ; pas un
   signe → il sort.
4. **Q07-Q09 (« 6 2 »).** La planche dit seulement si le 6 placé devant un 2 a la MÊME forme que le б ordinaire (nul).
   - ≥ 2/3 en б : aucune différence de forme → la planche n'appuie ni ne réfute « 62 = men » ; la question reste au décodeur v3
     (jeton 62) et à une lettre neuve.
   - ≥ 2/3 en « autre forme » (ou une remarque « lié au 2 ») : un signe distinct existe devant 2 → appui à « 62 = jeton » (proposition
     probable de v3, toujours sans mesure).
   - 0 ou 5 : le 6 est mal lu à ce rang → correction locale en v2 de la transcription.
5. **Contrôles** : ≥ 3/4 justes → points 1-4 appliqués ; ≤ 2/4 → planche non utilisée.
6. **Une seule mesure** : aucune seconde planche sur ces positions, quelle que soit la réponse. Une v2 hachée est possible AVANT
   toute réponse (boîtes recalées, exemple retiré), jamais après.

## Ce que la planche peut changer, au mieux et au pire (information seulement)
Statut : **LECTURE NON VALIDÉE** (clé v2 : 0,693 < 0,85, marge +0,294 < +0,30 ; plus de paire vierge). La planche ne touche ni la
mesure f. 188 (dépensée), ni ce statut, ni la règle des 95 % de Daniel ; elle corrige seulement des lectures de chiffres.
- **Pire** (contrôles ≤ 2/4, ou tout indécis, ou formes confirmées telles que transcrites) : rien ne change ; fiche 72,8 %
  (4 018/5 521) inchangée ; « 341 ou 314 » reste ouvert.
- **Mieux** (Signor tranché + 5 et 4 corrigés + « 62 » distinct) : sur la fiche notée, au plus ≈ 12 lettres de « Signor »
  (2 × 6, f. 174 : 696/904 = 77,0 % → ≈ 78,3 %), 2 jetons de f. 188 (≈ 2-6 lettres, 70,0 % → ≈ 70,7 % au plus) et les ≈ 11
  « 62 » des quatre lettres (≈ 33 lettres, ≈ +0,6 point sur l'ensemble). Total au mieux : ≈ 72,8 % → ≈ 73,8 %. Très loin de 95 %.
- La planche ne prédit rien pour une lettre neuve et ne compte jamais pour 0,85 ni pour 95 %.

13 questions (9 cibles + 4 contrôles). Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; 9 cibles et 4 contrôles découpables.
- Boîtes recalées sur la planche-contact (zoom ×10) : Q01 et Q02 (174r.01 : la boîte v1 du 4 empiétait sur le 3 précédent et celle
  du 1 coupait le 4 ; v2 : 4 = x 3866-3894, 1 = x 3895-3911) ; Q07 (188r.12 : la boîte v1 encadrait le 5 de « 95 », pas le 6) ;
  Q08 (174r.05 : la boîte v1 prenait la fin du 2 précédent) ; K4 (188r.08 : la boîte v1 prenait la barre du 4 précédent).
- Remarque notée d'avance : en 174r.01, la barre du 4 rejoint le 1 suivant (ligature « 41 ») ; une réponse « impossible à
  distinguer » y est plausible et se traite comme au § Effets (indécis).
- Effets et seuils inchangés. Spécification : `spec-v2.json` ; hachés dans REGLE-SELECTION-v2.sha256. 13 questions (9 + 4).
