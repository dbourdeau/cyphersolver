# PREREG-v2 — validation de la LECTURE du f. 474 par la copie en clair Calig. C III f. 102r-v
BL Cotton MS Caligula C III f. 474 (anc. 515), John Leslie, évêque de Ross → Thomas Howard, duc de Norfolk, Chatsworth, 11 octobre.
Fil 🔓, 2026-12-04. Figé AVANT toute ouverture des images f102-clair/. **Mesure unique, jamais refaite, seuils jamais assouplis.**
Le PREREG v1 (mesure/PREREG.md, M = 0,8457, NON VALIDÉE) reste tel quel ; ce PREREG-v2 mesure autre chose : l'accord de la lecture avec une vérité terrain d'époque.

## 0. État au moment du gel, et ce qui est déjà connu (déclaration de contamination)
- Clé : `../mesure/KEY.json` (inchangée depuis le v1). Transcription chiffrée : `../consensus.json` (accord A∩B, règle d'arbitrage v1).
- Lecture : `../LECTURE.md`, modifiée pour la dernière fois le 2026-12-04 à 16:07:40, copiée telle quelle dans `LECTURE-FIGEE.md` (hachée ci-dessous). Elle est ANTÉRIEURE à la lecture de Boyd (CSP-521-RAPPROCHEMENT.md, 18:04) : aucune correction tirée de Boyd n'y figure (elle porte encore « {lyke} euil »).
- Ce que le fil connaît déjà du clair, avant toute image :
  1. l'analyse de Boyd, CSP Scotland III n° 521 (1903), avec ses citations modernisées partielles. Elle annonce au moins un désaccord sur un mot SÛR : L15 « euil » (Boyd : « weil ») ;
  2. via `PROVENANCE.txt` (lu sur instruction) : l'incipit de la copie (« Synce my last wrytinge wt Goodyeres boye the Quene of Scottes hathe dealte wth mr Secretarye Cecill… »), la formule finale (« At Chatsworthe the xj daye of October, yor humble servant, Rosse »), l'intitulé et une date marginale « 1571 ».
  Ces connaissances n'ont servi à AUCUN choix de ce PREREG. La table d'équivalences (§4) est une table générique moyen-écossais ↔ anglais, sans entrée tirée de ces citations.
- La copie est probablement en orthographe ANGLAISE (cf. incipit : « hathe dealte » pour « hes delt »). C'est un risque d'échec assumé : la normalisation (§4) est fixée maintenant et ne sera pas élargie après coup.

## 1. Planche ross-0412 : règle mécanique d'application des réponses de Brice
La planche `_planches-reponses/ross-0412-mobile.html` (20 q.) attend les réponses de Brice (format copié : « Ross : 1 f2, 2 f1 (remarque), … »). Clé privée : `../planche-0412/cle-PRIVEE-ross-0412.json`. Effets figés question par question : `PLANCHE-EFFETS.tsv`. Script : `apply_planche.py` (sorties `DECHIFFREMENT-APPLIQUE.json`, `consensus-v2.json`, `PLANCHE-APPLICATION.json`).
- R1. Réponse **fN** → le signe est remplacé par la forme N (dans `consensus-v2.json`).
- R2. « aucune », « impossible », « illisible », « pas un signe » → le signe devient **‹irrésolu›**.
- R3. Pas de réponse → le signe reste tel qu'il est figé.
- R4. Contrôles cachés q08, q12, q19 : jamais appliqués au texte. Si **2 contrôles ou plus sont faux**, TOUTES les réponses sont écartées et le déchiffrement figé reste tel quel.
- R5. Effet sur les mots : seul le jeton désigné dans `PLANCHE-EFFETS.tsv` peut changer. Un jeton SÛR dont la réponse n'est pas la forme présupposée devient NON SÛR. **Aucune promotion** : aucun jeton NON SÛR, {probable} ou code ne devient SÛR. Aucune autre modification de la clé, de la transcription ou de la lecture n'est possible : pas de relecture, pas de nouvelle valeur de code, pas de rapprochement.
- Portée réelle, établie d'avance : seules **q05 (« last », L01)** et **q18 (« wryting », L01)** touchent un mot SÛR. Elles ne peuvent que retirer au plus 2 mots du dénominateur. Les 15 autres questions portent sur des codes ou des passages déjà ‹irrésolus› ; elles ne changent pas la métrique, mais elles sont appliquées au texte chiffré.
- Remarques libres de Brice : consignées et jamais appliquées.

## 2. Déchiffrement figé
`extract_lecture.py LECTURE-FIGEE.md` → `DECHIFFREMENT-FIGE.json` : 377 jetons, dont **202 SÛRS**, 69 {probables}, 17 non sûrs (‹…› / [restitué]), 89 codes.
- Les règles de découpage sont en tête du script.
- Est SÛR un mot de LECTURE sans aucun des signes ‹ › { } [ ].
- Un mot coupé en fin de ligne (« freind-|ship ») ne forme qu'un jeton.
- Après la planche, le déchiffrement mesuré est `DECHIFFREMENT-APPLIQUE.json` (ou `DECHIFFREMENT-FIGE.json` si R4 écarte les réponses, ou si aucune réponse n'est donnée).

## 3. Transcription du clair f. 102r-v (Phase 2, AVANT tout alignement)
- Zone : le corps de la lettre, du premier mot du texte jusqu'à la signature incluse. Sont exclus l'intitulé, l'endos, les annotations marginales (dont la date marginale) et les mots biffés. Les ajouts interlinéaires sont insérés à leur place.
- Orthographe : conservée lettre à lettre. Les abréviations sont développées entre crochets (`w[i]t[h]`, `y[ou]r`, `th[e]`, `m[aiste]r`) ; un mot illisible est noté `‹?›`.
- Passe A : Claude (🔓), qui connaît le déchiffrement : biais déclaré.
- Passe B : sous-agent Opus AVEUGLE. Il n'a accès ni à LECTURE*, ni à CSP-521*, ni à PROVENANCE.txt, ni à prereg-v2/, ni au chiffre. Il reçoit les images f102-clair/ et ces règles seulement.
- Consensus : `build_clair.py CLAIR-A.txt CLAIR-B.txt [ARBITRAGE-C.tsv]`.
  - Accord → mot retenu.
  - Litige → 3ᵉ lecture ciblée par un agent aveugle (même cloison que B). Si elle égale A ou B, ce mot est retenu ; sinon **B prévaut**.
- Le taux d'accord A/B est publié tel quel.
- Fichiers attendus : `CLAIR-A.txt`, `CLAIR-B.txt`, `ARBITRAGE-C.tsv` (facultatif), `CLAIR-CONSENSUS.json`, tous hachés avant la mesure.

## 4. Normalisation orthographique XVIᵉ (fixée, `measure_v2.py: norm`, appliquée aux deux côtés)
1. Minuscules ; ſ → s ; & → and. Retrait de tout ce qui n'est pas a-z : crochets d'abréviation (le développement est gardé), ponctuation, chiffres.
2. quh → wh ; sch → sh ; ck → k.
3. **u/v/w → u ; i/j/y → i**.
4. Participe écossais : finale -it (mot ≥ 5 lettres) → -ed.
5. **Lettres doublées** réduites à une.
6. e final retiré (mot ≥ 4 lettres).
- **Abréviations** : développées à la transcription (§3), puis les crochets sont retirés (étape 1).
- **Équivalences** écossais ↔ anglais : `EQUIVALENCES.tsv` (49 paires génériques, symétriques, normalisées au chargement).

## 5. Alignement et métrique
- Alignement global (Needleman-Wunsch) de la suite des jetons du déchiffrement (tous statuts confondus, dans l'ordre) sur la suite des mots du clair.
  - Jeton à lettres face à un mot du clair : +3 s'il est « confirmé », −1 sinon.
  - Jeton code (ou sans lettres) : 0, c'est un joker.
  - Trou : −1.
  - En cas d'égalité au retour, l'ordre de priorité est : diagonale, puis saut d'un jeton du déchiffrement, puis saut d'un mot du clair.
- Un mot d est **confirmé** par un mot c si norm(d) = norm(c), OU si (norm d, norm c) figure dans EQUIVALENCES, OU si la distance de Levenshtein entre les formes normalisées est ≤ 1 (les deux formes ont ≥ 4 lettres), OU si elle est ≤ 2 (les deux formes ont ≥ 8 lettres).
- **M = (mots SÛRS alignés en diagonale sur un mot du clair qui les confirme) / (nombre de mots SÛRS)**, sur L01–L23 entières. Un SÛR non aligné compte comme non confirmé.
- Rapports secondaires (NON décisionnels) : M sur L01–L12 et sur L13–L23 ; liste des SÛRS non confirmés, avec le mot du clair en face.

## 6. Contrôles (200, définis d'avance)
- Contrôle k : une permutation σₖ de l'alphabet des valeurs-lettres de KEY.json (20 lettres : a b c d e f g h i l m n o p r s t u w y). Elle équivaut à permuter les valeurs de la clé entre ses signes-lettres.
- σₖ est appliquée à chaque lettre de chaque jeton à lettres du déchiffrement (SÛR, {probable}, non sûr). Les codes restent inchangés.
- Mêmes alignement, critère et métrique.
- Générateur : `random.Random(20261205102)`, 200 `shuffle` successifs de la liste triée.

## 7. Décision
**VALIDÉE si et seulement si M ≥ 0,85 ET M ≥ max(contrôles) + 0,30.** Sinon NON VALIDÉE.
- La mesure est unique : pas de nouvelle mesure, pas de seuil assoupli, pas de nouvelle normalisation, pas de nouvelle équivalence, pas de seconde transcription après avoir vu le résultat.
- Le résultat est consigné dans `RESULTAT-VALIDATION.md` avec le JSON brut.
- Toute correction de LECTURE.md (ex. « euil » → « weil ») est faite APRÈS la mesure, avec la mention « corrigé d'après Calig. C III f. 102, après la mesure ». Elle ne rétroagit jamais sur M.

## 8. Commandes de la Phase 2 (dans cet ordre)
```
/usr/bin/python3 -I apply_planche.py "<réponses Brice>" .
# transcriptions A puis B (aveugle) → CLAIR-A.txt, CLAIR-B.txt ; [ARBITRAGE-C.tsv]
/usr/bin/python3 -I build_clair.py CLAIR-A.txt CLAIR-B.txt [ARBITRAGE-C.tsv] > CLAIR-CONSENSUS.json
shasum -a 256 DECHIFFREMENT-APPLIQUE.json CLAIR-*.txt CLAIR-CONSENSUS.json > AVANT-MESURE.sha256
/usr/bin/python3 -I measure_v2.py DECHIFFREMENT-APPLIQUE.json CLAIR-CONSENSUS.json EQUIVALENCES.tsv ../mesure/KEY.json 200 20261205102 > MESURE-V2-RESULTAT.json
```
Essais à blanc faits AVANT le gel sur des clairs SYNTHÉTIQUES seulement (dans le scratchpad, jamais sur f. 102) :
- clair = les mots de la lecture elle-même → M = 1,0 ;
- clair = les mêmes mots mélangés → M = 0,149 ;
- contrôles ≈ 0,01 ;
- planche : R1-R5 et R4 vérifiés sur des réponses fictives.

## 9. Fichiers gelés
Voir `PREREG-v2.sha256` : ce fichier-ci, les scripts, les tables, le déchiffrement figé, la LECTURE copiée, KEY.json, consensus.json, la clé privée et la page de la planche, la règle d'arbitrage v1. Horodatage RFC 3161 du manifeste : `PREREG-v2.sha256.tsr`.
