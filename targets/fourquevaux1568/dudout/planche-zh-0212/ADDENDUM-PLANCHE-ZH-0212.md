# Addendum — planche aveugle fourquevaux-zh-0212 (Z / Zh en P2-L18+), dépouillement
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout. Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan.
🔴 Images privées : aucune vignette ni image n'est citée ou copiée ici. **Aucun fichier gelé modifié** (RELEVE-V2, KEY-v2, REF-V2, RESULTAT-v2, FICHE-v3).
Ce n'est **pas une mesure** : la mesure v2 (0,874) est dépensée. Seule la lecture par le sens (post-hoc) est recomptée, selon la règle.

## Pièces vérifiées avant dépouillement
- Règle : `planche-zh-0212/REGLE-SELECTION.md`, contrôle `REGLE-SELECTION-v2.sha256` (haché 20:39:05 CET, avant toute réponse) : **6/6 OK**
  (REGLE-SELECTION.md 30eef43a…1ca9, spec-v2.json d7042bbd…d045b, planche_core.py 6071fb5c…7529, effets_zh.py e8328834…c72).
  Le contrôle v1 (`REGLE-SELECTION.sha256`) échoue sur REGLE-SELECTION.md, make_spec.py, make_planche.py : attendu, ce sont les modifications v2 déclarées avant les réponses.
- Clé privée : SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/planches-prive/fourquevaux-zh-0212/cle-PRIVEE-fourquevaux-zh-0212.json`
  (sha256 13449fdc…b320e) ; son champ `regle_sha256` recopie les deux manifestes ci-dessus, à l'identique.
- Réponses : `_planches-reponses/reponses-fourquevaux-zh-0212.json` (export du 2026-12-02T22:14:37Z), présent, non recréé.
- Notation mécanique : choix → `formes[choix]['forme']` de la clé privée ; indécis → étiquette actuelle (Zh) gardée.

## Contrôles cachés : 3/3
| q | contrôle | attendu | réponse | forme |
|---|---|---|---|---|
| q02 | K1 P2-L04 n°7 (Zh de « affection ») | Zh (forme 2) | forme 2 | **Zh** ✔ |
| q11 | K2 P2-L05 n°15 (Z de « partout ») | Z (forme 1) | forme 1 | **Z** ✔ |
| q09 | K3 P2-L13 n°2 (Z de « dune ») | Z (forme 2) | forme 2 | **Z** ✔ |
Seuil de la règle (≥ 2 manqués → planche non utilisée ; 1 → confirmations seules) : **0 manqué → planche utilisée en entier.**

## Cibles (17), une par une
| q | cible | lieu | réponse | forme | étiquette retenue (addendum) |
|---|---|---|---|---|---|
| q13 | A19 | P2-L19 n°7 | « aucune / autre forme », remarque « 3 » | **indécis** | Zh (gardée) |
| q07 | A20 | P2-L20 n°27 | forme 2 | Z | Z |
| q06 | A21 | P2-L21 n°4 | forme 2 | Z | Z |
| q12 | A22 | P2-L22 n°3 | forme 1 | Z | Z |
| q01 | **B23** | P2-L23 n°30 (décisive) | forme 2 | Z | Z |
| q03 | A24 | P2-L24 n°10 | forme 1 | Z | Z |
| q05 | A25 | P2-L25 n°2 | forme 1 | Z | Z |
| q04 | A26 | P2-L26 n°8 | forme 1 | Z | Z |
| q17 | A27 | P2-L27 n°24 | forme 1 | Z | Z |
| q20 | A28 | P2-L28 n°6 | forme 2 | Z | Z |
| q16 | A29 | P2-L29 n°13 | forme 2 | Z | Z |
| q19 | **B30** | P2-L30 n°21 (décisive) | forme 1 | Z | Z |
| q14 | A31 | P2-L31 n°17 | forme 2 | Z | Z |
| q18 | A32 | P2-L32 n°7 | forme 2 | Z | Z |
| q10 | A33 | P2-L33 n°7 | forme 2 | Z | Z |
| q15 | A34 | P2-L34 n°8 | forme 1 | Z | Z |
| q08 | A35 | P2-L35 n°3 | forme 2 | Z | Z |
**16 cibles → Z, 0 → Zh, 1 indécise.**

q13 (A19) : la question n'offre que **deux formes** (forme 1 = Z, forme 2 = Zh) ; il n'existe **pas de forme 3**. La remarque « 3 » ne peut donc
désigner aucune forme proposée ; selon la règle, une remarque est une note, jamais une valeur, et « aucune / autre forme » = indécis.
A19 reste `Zh`. (Si Brice voulait dire autre chose — un 3ᵉ signe, un « 3 » lu dans la vignette —, c'est à lui de le préciser ; aucune seconde
planche n'est permise sur ces positions, règle §5.)

## Effets (pré-écrits, appliqués aux seules cibles)
1. **Étiquettes** : les 16 cibles ci-dessus passent de `Zh` à `Z` dans cet addendum ; RELEVE-V2 reste gelé. Les 23 autres `Zh` de P2-L18+ non mis en
   question restent `Zh` (pas de généralisation). Note : **dérive Z→Zh confirmée sur 16/17 lignes testées (L20-L35)**, L19 indécise.
2. **Recompte de la lecture** (`effets_zh.py` à l'identique, ensemble « 17 sauf A19 », mêmes 419 mots) :
   | état | exacts | à moitié | ‹manqués› | lus par le sens |
   |---|---|---|---|---|
   | avant (RELEVE-V2 brut) | 277 | 117 | 25 | 394/419 = 94,0 % |
   | **après la planche** | **284** | 110 | **25** | **394/419 = 94,0 %** |
   Mots qui changent : B23 « uze » ‹manqué› → {à moitié} ; B30 « fere » {à moitié} → ‹manqué› ; 7 mots {à moitié} → exacts
   (induisant, ieu, ceulx, uenir, sceu, puisante, uoisins). Résultat identique à la ligne « les 17 = Z » écrite d'avance (A19 n'est pas décisive).
3. **Réponse à la question de Brice : NON, 95 % n'est pas atteint** (il faudrait 399/419). Le pourcentage ne bouge pas ; la correction améliore
   la qualité (7 exacts de plus), pas le nombre de manqués. Fourquevaux reste **read in part** sur la portion pré-enregistrée entière.

## Ce qu'il faudrait modifier ailleurs (rien n'est modifié ni posté ici)
- **FICHE-LECTURE-v3.md** (gelée ; à faire en v4 ou en note) : la phrase « pas sur la portion entière (94 %), à cause d'une dérive du relevé,
  pas de la clé » est **inexacte** pour la cause du plafond. Formulation proposée : « dérive Z→Zh confirmée en aveugle (16/17, contrôles 3/3) ;
  corrigée, elle donne 284 exacts au lieu de 277 mais laisse 25 manqués (94,0 %) ; les manqués de fin de p. 2 viennent des codes du nomenclateur
  absents de l'entraînement (que, Sa Majesté, ce, aux…) et d'un `Ib` (= f) où le sens attend *i* (« qfofilz » = « quoi ilz »). » Même nuance
  pour la ligne « suite de p. 2 (dérive d'étiquetage Zh/Z du relevé) » du tableau.
- **PR #1171 chez Daniel** (corps `_publication/PR-pau1567-1568-body.md`, § « Why read in part ») : les phrases « Most misses come from a
  labelling drift in the blind transcription, not from the key » et « A label correction checked on the image (a blind plate) could lift it »
  sont **démenties** par la planche. Proposition (anglais, à poster plus tard par l'orchestrateur, pas par ce sous-agent) : « A blind plate
  (3/3 hidden controls) confirmed the u/v `Zh` drift at 16 of 17 tested places. Correcting those labels gives 284 exact words instead of 277 but
  leaves 25 misses (94.0 %): the remaining misses come from nomenclator codes unseen in training, not from the drift. Status stays read in part. »
  Le statut et les chiffres de la PR (94 %, 394/419, 277 exacts pour le décodage brut) restent justes.

## Ce qui reste ouvert
- A19 (q13) indécise : remarque « 3 » à faire préciser par Brice, pour note seulement (pas de seconde planche).
- Les 23 autres `Zh` de P2-L18+ non testés (dont L36) : probablement Z, non revendiqué.
- Seule piste vers 95 % hors planche : nomenclateur (codes absents de l'entraînement) et `Ib`/i — interprétation post-hoc, pas une mesure ;
  p. 3 reste en réserve neuve.
