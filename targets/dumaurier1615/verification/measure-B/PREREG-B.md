# PREREG-B — système B de Du Maurier en 1615 = table B2 de 1623 ? (BnF fr. 15956, lettre du 4 novembre 1615)
Rédigé le 09/12/2026 vers 11 h 10 (Paris), AVANT toute transcription neuve des vues 436-437 et avant toute mesure.

## Hypothèse
La lettre de Du Maurier à Puysieulx du 4/11/1615 (vue 436 page D, vue 437 pages G et D ; f. 431-432) est chiffrée avec la même clé
que sa dépêche du 3/04/1623 (BnF fr. 15954), dont la table a été reconstruite le 07/12/2026 sur les seules gloses de 1623.

## Clé gelée (telle quelle, rien n'est retouché)
- `TABLE-B2-1623-GELEE.tsv` = copie octet pour octet de `bnf-hollande-1600-1623/b2/TABLE-B2.tsv` (modifiée pour la dernière fois
  le 07/12/2026 10:33) — sha256 db45340e2684f2eecdcf6c23d72e50daedfd672d9bbf57d412b710bc76377152.
- Conversion mécanique `key_from_b2.py` (sha256 b27f027a27c14d9b114b204432591ed41677ac0197f6d14ee65bbfa5baf9c724) : codes
  d'attest_total ≥ 2, valeur = 1re alternative, sans '?' ni parenthèses, normalisée → `KEY-B2-1623-GELEE.tsv` (61 codes) —
  sha256 72f112a1c31c27985194a1a502df19c420b2d8fbf498ea6bb030c629ff9f4057. Aucun alias : la transcription emploie les noms de 1623.
- Rappel : ces vues ont servi à l'entraînement T3 (comparaison qualitative avec B2, HANDOFF §1) ; la table n'a PAS été modifiée
  depuis (sha identique à l'original). Les transcriptions T3 ne servent pas à la mesure.

## Procédure (dans cet ordre)
1. Un sous-agent neuf transcrit le CHIFFRE seul de v436 D, v437 G, v437 D avec positions (`CONSIGNE-CHIFFRE-B.md`, sha256
   8ebf0157763b3f0a456faff8ddb42ffe221b59c9a23cfd2316324efce03fc7c3), sans la glose, avec la seule référence de noms B2-1623.
   Son fichier est haché et horodaté (RFC 3161 DigiCert) avant l'étape 2.
2. Un autre sous-agent neuf transcrit la GLOSE seule avec positions (`CONSIGNE-GLOSE-V2.md`, sha256
   f28ff732dc5125a77121322ba69a83c1fd4d514c04f12a5a83ee03095396f294) ; il ne voit ni la clé ni le chiffre transcrit.
3. Mesure unique : `mesure_v2-GELE.py` (sha256 fa666903aba020ad5f47909809cd4b02bb3f1abdae21b8eb9548ded184ddf07f)
   `--key KEY-B2-1623-GELEE.tsv --pages v436,v437 --chiffre CHIFFRE-B-436-437.tsv --glose GLOSE-B-436-437.tsv`.

## Règle de score (dans le script, fixée)
- Jetons comptés = jetons GLOSÉS seulement (géométrie : x à ±35 px d'un mot de glose rattaché à la rangée, ou entre deux mots
  rattachés séparés de ≤ 160 px ; rattachement : même page et côté, dy = y_rangée − y_mot dans [−10, 80] px). Les jetons
  sans glose au-dessus sont exclus du décodé et du dénominateur. Codes absents de la clé : non décodés (chaîne vide).
- S = LCS(décodé, glose) / longueur(décodé), sur la lettre entière (une chaîne chacun ; ordre v436 D, v437 G, v437 D).
- 200 témoins : permutations des valeurs de la clé entre ses codes (random.Random(1615)), même couverture.
- **PASS si S ≥ 0,85 et S ≥ max(témoins) + 0,30.** Sinon ÉCHEC, publié tel quel ; pas de seconde mesure sur cette lettre.

## Ce qu'un PASS permettra de dire
« La clé B2 de 1623 servait déjà en novembre 1615 » (attestation de la clé sur 1615-1623). Ce n'est pas un déchiffrement nouveau :
la lettre est glosée d'époque.
