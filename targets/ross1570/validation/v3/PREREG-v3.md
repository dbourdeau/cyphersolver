# PREREG-v3 — validation de la LECTURE v3 (Fable) du f. 474 par la copie en clair Calig. C III f. 102r-v
Fil 🔓, 04/12/2026. Figé AVANT l'ouverture de la QUARANTAINE f102 (prereg-v2/QUARANTAINE-f102-passeB/) et AVANT toute ouverture des images f102-clair/ par le fil. **Mesure unique, jamais refaite, seuils jamais assouplis.**
Ce PREREG remplace le v2, qui n'a jamais été mesuré : la lecture a changé avant la mesure (consigne de Brice : passage Fable, puis « applique ses préconisations »). Le v2 reste archivé, non mesuré.

## 0. Origine de la lecture, et contamination déclarée
- **Clé et lecture v3** : celles de Fable (API, 04/12, 3,63 USD), adoptées MÉCANIQUEMENT et intégralement :
  - `fable-sources/007-*` (alphabet, corrections, transcription corrigée, lecture) ;
  - `009-TESTS-FABLE.md`.
  Le fil n'a fait AUCUN tri ni AUCUNE retouche.
- Seule exception : 3 conflits avec la planche ross-0412 de Brice, où la planche prévaut (voir `TRANSCRIPTION-v3.txt` et l'en-tête de `LECTURE-v3.md`) :
  - L11 : p (q07) au lieu du code P ;
  - L13#8 : ‹q06› au lieu de S ;
  - L21 : ‹q02› au lieu de S.
  Les trois mots touchés étaient {probables} : la liste des mots SÛRS n'en est pas modifiée.
- **Ce que le fil 🔓 connaît déjà du clair** :
  1. l'analyse de Boyd (CSP Scotland III n° 521) ;
  2. l'incipit, la fin, l'intitulé et la date marginale de la copie f. 102, via PROVENANCE.txt ;
  3. une dizaine de mots douteux de la passe B, cités dans le rapport du sous-agent : « this thursday », « lake/loke », « shald », « hat », « foor », « twisdaye », « Angosus », « mariynge », « Scotten », « Chastworthe xj ».
  **Rien de cela n'a d'effet sur la clé ni sur la lecture**, qui viennent de Fable. Fable n'a reçu que FABLE-PAQUET/, en texte seul et sans rien de f. 102, de Boyd ni de PROVENANCE ; il a aussi vu 8 vignettes du f. 474.
- Le fil fera la passe A du clair en connaissant la lecture. La passe B (aveugle) est déjà faite et sous scellé (sha256 `459294e0…`, consigné avant le gel). La règle de consensus (§3) fait prévaloir la passe aveugle.

## 1. Déchiffrement mesuré
- `LECTURE-v3.md` (copie identique à `../LECTURE-v3.md`) donne `DECHIFFREMENT-v3.json` par `extract_lecture_v3.py`.
  - L'extracteur reprend les règles de la v2, plus : « · » supprimé, « ' » retiré, {X} majuscule seule (hors I) traité comme code joker, ‹qNN› traité comme code, « . » omis.
  - Résultat : 364 jetons, dont **195 SÛRS**, 70 {probables}, 62 non sûrs et 37 codes.
- **Dénominateur = les 195 mots SÛRS**, c'est-à-dire les mots que Fable classe sûrs (sans ‹ › { } [ ]).

## 2. Clé des contrôles
`KEY-v3.json` reprend les valeurs-lettres de l'alphabet Fable : 8 e, w a, H s, x t, E r, n i, 3 h, a n, Q o, 4 l, + m, 6 f, L d, A g, z p, f b, 7 y, c c, p u, T w, F k, O x. L'alphabet des contrôles compte donc 22 lettres : a b c d e f g h i k l m n o p r s t u w x y.

## 3. Transcription du clair (après le gel)
Mêmes règles que PREREG-v2 §3 :
- zone = le corps de la lettre, jusqu'à la signature ;
- orthographe conservée, abréviations développées entre [ ] ;
- passe A = le fil (biais déclaré) ; passe B = la passe aveugle sous scellé ;
- consensus par `build_clair.py`, identique au v2 ;
- en cas de litige, une 3ᵉ lecture ciblée par un agent AVEUGLE tranche si elle égale A ou B ; sinon **B prévaut**.

## 4. Normalisation, alignement, métrique, contrôles, décision
Ils sont IDENTIQUES à PREREG-v2 §4 à §7. Les fichiers `measure_v2.py`, `build_clair.py` et `EQUIVALENCES.tsv` sont recopiés sans changement ; leur sha256 est égal à celui de prereg-v2.
- Métrique : M = part des mots SÛRS confirmés par le clair aligné, sur L01–L23.
- Contrôles : 200 permutations de l'alphabet des valeurs-lettres (§2), générateur `random.Random(20261205102)`.
- **VALIDÉE si et seulement si M ≥ 0,85 ET M ≥ max(contrôles) + 0,30.**
- Mesure unique : pas de nouvelle mesure, pas de seuil assoupli, pas de nouvelle normalisation ni équivalence, pas de seconde transcription. Les rapports L01–L12 / L13–L23 sont secondaires et non décisionnels.

Commande :
```
/usr/bin/python3 -I measure_v2.py DECHIFFREMENT-v3.json CLAIR-CONSENSUS.json EQUIVALENCES.tsv KEY-v3.json 200 20261205102 > MESURE-V3-RESULTAT.json
```
Avant la mesure : `AVANT-MESURE.sha256`, qui couvre CLAIR-A.txt, CLAIR-B.txt, ARBITRAGE-C.tsv (s'il existe), CLAIR-CONSENSUS.json et DECHIFFREMENT-v3.json.

## 5. Fichiers gelés
Voir `PREREG-v3.sha256`. Horodatage freetsa du manifeste : `PREREG-v3.sha256.tsr`.
