# Planche vanhaeften-0812 — relecture aveugle CIBLÉE des chiffres et marques contestés (règle écrite et hachée AVANT la construction de la planche)
Claude Opus 5.5 (sous-agent, fil 🔓), 08/12/2026, pour Brice Dudout (demande du 08/12 : « Van Haeften : prépare des planches après un coup de Fable API »).
Volets chiffrés sans clair, lots A-C, NA 2.01.08 inv. 241 (R. van Haeften, Vienne 1797-1798). Sources : nos transcriptions
`../chiffre-sans-clair/LOT-{A,B,C}/CHIFFRE-*.txt` (gelées 14:30:03 GMT) et le recontrôle Fable du 08/12
(`PISTES-AUTO/fable-api/lots/vanhaeften-0812/out/20261208-154229/conteneur/008-RECONTROLE-TRANSCRIPTION.tsv`, `008-TRANSCRIPTION-FABLE-*.txt`).
**Aucun fichier gelé n'est modifié.** Images Nationaal Archief : privées, la planche n'est publiée nulle part (ni site, ni PR, ni artifact).

## Règle de sélection des cibles
Une cible = un signe (un chiffre, ou la marque au-dessus d'un nombre) qui remplit l'une des deux conditions :
1. notre transcription et celle de Fable diffèrent sur ce signe (désaccord de forme) ;
2. ou les deux s'accordent mais Fable le classe douteux ET sa lecture change la valeur décodée (jeton sûr ou probable de la v3 d'un côté).
Ne sont PAS retenus : les doutes sans désaccord et sans effet (v0484 L05 g2, v0311 L03 g3, v0042 L08 g10, v0278 L06 g11), la ligne dupliquée
de v0041 (artefact de saisie, pas une question de forme), les trois groupes biffés de v0311 L07, et ce qui n'est pas dans les recadrages
(v0311 L09, en-tête de v0497). Résultat : 15 cibles (10 qui changent la lecture, 5 désaccords sans effet aujourd'hui).

## Présentation (consignes de Brice)
Un signe par question, encadré en rouge ; vue de la ligne (voisins visibles) puis le groupe agrandi ; aucune valeur, aucun mot, aucune
hypothèse de Fable dans la page. Options = FORMES (2 ou 3), chaque forme montrée par 2 exemples découpés sur la MÊME vue, pris dans des
groupes de valeur « sûr » dans la v3 et transcrits à l'identique par nous et par Fable (pour « sans marque » : groupes transcrits sans marque
par les deux) ; plus « autre / aucune » et « ? ». Pour une marque, la vignette montre le groupe entier avec sa marque (ou sans).
Les exemples ne recouvrent jamais le groupe interrogé (contrôle dans le script). Une seule page HTML, vignettes JPEG légères (≤ 200 Ko),
bouton « Copier » qui produit « Planche Van Haeften : 1 f1, 2 f2… ». Ordre des questions et des options tiré au sort (graine 2410812,
dans le spec), référence (notre transcription) répartie entre les places, contrôles jamais en tête ni consécutifs.

## Cibles (15) — forme de référence = notre transcription
| code | lieu | nous → Fable | ce que change la réponse |
|---|---|---|---|
| D1 | v0041 L05 g10, 3e chiffre | 684° → 687° | 4 : 684° absent ; 7 : 687° = deel (sûr) |
| D2 | v0042 L02 g11, 3e chiffre | 334"? → 337" | 4 : {op een} ; 7 : {opzigt} |
| D3 | v0093 L06 g1, 1er chiffre | 438" (Fable : non tranché) | 4 : absent ; 7 : 738" = is (sûr) |
| D4 | v0093 L01 g11, 2e chiffre | 373-? (Fable : 373-, moyenne) | 7 : aan (sûr) ; 4 : 343- = {geheel} |
| D5 | v0021 L01 g9, 1er chiffre | 470-? → 770-? | aucun (absents) |
| D6 | v0278 L07 g1, 2e chiffre | 748?° → 778°? | aucun (absents) |
| D7 | v0278 L07 g13, 3e chiffre | 834- → 837-? | aucun (absents) |
| M1 | v0310 L01 g5, marque | 812 → 812" | sans : absent ; deux traits : {pre} |
| M2 | v0310 L01 g7, marque | 835 → 835- | sans : waren ; barre : zijn |
| M3 | v0310 L01 g11, marque | 230 → 230- | sans : absent ; barre : om |
| M4 | v0310 L06 g4, marque | 600 → 600- | aucun (absents) |
| M5 | v0497 L06 g6, marque | 358 → 358- | sans : absent ; barre : geworden |
| M6 | v0497 L07 g5, marque | 960 → 960° | aucun (absents) |
| M7 | v0093 L03 g3, marque | 961" (Fable : à relire) | deux traits : hors tranche ; barre : {moge} proposé |
| M8 | v0021 L02 g9, marque | 979 (Fable : anneau pâle possible) | sans : absent ; anneau : {ende} |

Options : D = deux formes (4 / 7) ; M1-M4, M7 = barre / deux traits / sans marque ; M5-M6 = barre / anneau / sans marque ;
M8 = anneau / sans marque / barre. Exemples exacts (vue, ligne, groupe, chiffre) : `spec-PRIVEE-vanhaeften-0812.json`.

## Contrôles cachés (3) — réponse connue : groupe sûr, dans un passage lu, transcrit à l'identique par nous et Fable
- K1 : v0311 L07 g2, 2e chiffre de 573 (= die, « om die zelfde reden ») : attendu **7** (options 4 / 7).
- K2 : v0277 L04 g1, 1er chiffre de 424 (= om, « om zich … nieuwe ») : attendu **4** (options 4 / 7).
- K3 : v0277 L02 g9, marque de 830- (= dat, « in het geval dat koning ») : attendu **barre** (barre / deux traits / sans marque).
Seuil : **2 contrôles manqués ou plus → planche non utilisée** ; **1 manqué → seules les réponses qui confirment l'une des deux
transcriptions (nous ou Fable) sont retenues, et seulement pour les cibles qui changent la lecture**.

## Effets écrits d'avance
« autre / aucune » et « ? » = indécis : le signe reste douteux, on garde notre transcription avec `?`.
1. Réponse = forme de notre transcription → notre transcription est confirmée (le `?` tombe s'il y en avait un).
2. Réponse = forme de Fable → la transcription est corrigée dans un fichier NOUVEAU daté (`TRANSCRIPTION-CORRIGEE-0812/`) ; les fichiers
   gelés ne sont pas touchés.
3. Une 3e forme (marques) → correction vers cette forme, signalée comme lecture d'un seul relecteur.
4. Les mots qui dépendent d'une cible passent de {probable} à sûr seulement si la cible confirmée donne une valeur `sûr` de la v3 et si le
   reste du mot est déjà sûr ; sinon ils restent {probable}. Aucune valeur de la table n'est modifiée ; aucune mesure n'est refaite.
5. **Une seule planche** sur ces positions : pas de seconde planche sur les mêmes cibles, quelle que soit la réponse. Une v2 hachée est
   permise avant toute réponse, jamais après.

18 questions (15 cibles + 3 contrôles).

## Limites déclarées
- Les marques M1-M6 sont nettement visibles sur l'image à l'œil du constructeur (barre ou deux traits ou anneau) : la question reste posée
  à l'aveugle parce que c'est un désaccord de transcription.
- Le 7 de ce scribe est penché et sa hampe passe sous le chiffre suivant : une vignette rectangulaire peut laisser voir un mince bout du
  chiffre voisin ; le reste est flouté par le script.
- Boîtes : segmentation automatique (`scripts/segmente_0812.py`), vérifiée à l'œil ligne par ligne ; 10 boîtes de chiffres relevées à la
  règle (zoom ×3) et une ligne corrigée (v0310 L01 : « 812. 26. » fusionnés) — voir `scripts/gen_spec_0812.py`.
