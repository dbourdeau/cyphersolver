# Planche guiche1551-2911 (n° 128) — résultat (29/11/2026)

Réponses de Brice (export 2026-11-29T20:51:58Z) enregistrées sans modification :
`reponses/reponses-guiche1551-2911.json`, sha256 `06b4bd091b1f34974e4a982e000eca0faf372b2ad70da4cde4d246b11f863d5f`.
Clé privée SPOF_2 `relectures-ia-2911/guiche1551/prive/cle-PRIVEE.json`, sha256 vérifié = `fcc286fa…` (SHA256-cle-privee.txt).
Règle REGLE-SELECTION.md sha256 `ec0d32aa…` (= REGLE-SELECTION.sha256), avenant 1 (cadres) ; critères appliqués tels quels.

## Contrôles : 3/3
K1 (q06) 3 ✓ · K2 (q13) # ✓ · K3 (q02) Q ✓.

## Cibles
| code | lieu | choix (forme) | remarque | décision (critères) |
|---|---|---|---|---|
| G2 | L0 rayée, x≈730 | g | — | concluante : Q → g (f) → « fit » |
| G3 | L0 rayée, trace après « cest » | 3 | — | concluante : e ajouté → « ceste » (le mot était déjà écrit « ceste » dans la lecture ; il est maintenant porté par un signe) |
| G4 | L1 rayée « croy q?e » | aucune / autre | « 9 ou un g » | non concluante : rien |
| G5 | L1 rayée « 5 » | 3 | — | concluante : 5 = e, noté (transcription recodée) ; le mot reste obscur |
| G6 | L4 « Dom » | f | — | concluante : F → f (d) → « Dom » |
| G7 | L6 « faci?ement » | W | — | concluante : X → W (l) → « facilement » |
| G8 | L6 « reduiroi? » | Q | — | concluante : 4 → Q (t) → « reduiroit » |
| G9 | L6 « ro? » | P | — | concluante : 8 → P (y) → « roy » |
| G10 | L10 « in?ormer » | g | — | concluante : p → g (f) → « informer » par la clé |
| G11 | L10 « ser?ice » | aucune / autre | « un 9 ou un g » | non concluante (indice de signe propre, noté sans application) |

Critère 3 (G4 + G11 même forme e ou A → homophone u/v) : non rempli. Les deux réponses « 9 ou g » vont dans le même
sens (une même forme « 9 à queue » aux deux lieux) mais une remarque n'ajoute rien : rien n'est appliqué.

**Erratum à REGLE-SELECTION.md (gelée, non modifiée)** : la ligne G2 dit « L0 (rayée) 8ᵉ signe » ; lire **« 9ᵉ signe »**.
Vérifié sur l'image : le cadre (708,140,750,225) est sur le 9ᵉ jeton de L0 (après le 4 ouvert de « Die-o » à x≈640),
celui que vise l'effet « fit » (« dielt t it » → « … fit »). Erreur de compte dans le libellé, pas de cadre : réponse
gardée. Partout ailleurs (résultats, transcription recodée, profil, NOTES, corps de PR), G2 est nommé « 9ᵉ signe ».

## Mots gagnés
Lecture recodée `dudout/reading.md` (copie recodée de `texts/laguiche1551_reading.md`, mesure du dépôt, `v10_relabel.measure_detail`) : **0,887 → 0,898**
(165 mots lus + 21 trous → 168 + 19). Gagnés : « reduiroit », « roy » (plus de lettre suppléée), « fit » (ligne rayée).
« Dom », « facilement », « informer », « ceste » étaient déjà comptés lus (corrigés « à la main » par NOTES) : ils sont
maintenant portés par la clé, sans lapsus supposé. Toujours **read in part** (< 95 %) : les trous restants sont surtout
des mots clairs non copiés et les lignes rayées.

## Leçon d'alphabet / options
La forme « 9 à queue » (G4, G11) n'était pas proposée comme forme à part : l'option g (q à boucle sur hampe) ne lui
ressemble pas assez, et Brice hésite entre « 9 » et « g ». Planche refaite proposée (non faite) : G4 et G11 avec les
options « 9 à queue » (exemple pris à l'autre lieu, croisé), g, e, A, pour savoir si c'est une forme propre (homophone u/v ?).

## Livrable
Branche locale `dudout/guiche1551-planche128` (worktree `cyphersolver-pr/wt-guiche1551-planche128`), non poussée :
fichiers d'origine (guiche_ct.txt, reading_raw.txt, texts/laguiche1551_reading.md) intacts ; versions recodées dans
`targets/guiche1551/dudout/` (guiche_ct.txt, reading_raw.txt, reading.md), fichiers de planche dans `dudout/plate_2911/`, `sign_check` +
solution step + crédit dans profile.json. Corps de PR : `_publication/PR-guiche1551-planche128-body.md`.
