# PROTOCOLE v2 — lewenhaupt1707 — page vierge R0000913_00191 du duplicata glosé (17/12/2026)

Écrit et haché (SHA-256, dans `PROTOCOLE-V2.sha256` et `GEL-V2.md`) AVANT tout téléchargement ou ouverture de l'image `R0000913_00191`. Personne du projet ne l'a téléchargée ni ouverte. Décision de ✉️ (consigne de Brice) : une v2, une seule ; si elle échoue, le dossier est clos (pas de v3).

## 0. Pourquoi une v2 (rappel des faits)
- v1 (`PROTOCOLE.md` + `PROTOCOLE-AMENDEMENT-1.md`) : une mesure, **ÉCHEC** (A = 0,2386 ; meilleur témoin 0,1547 ; critère ≥ 0,85 ET + 0,30). Portion M (parallèle de 00184) grillée.
- Cause : l'appariement ligne de glose ↔ ligne de chiffres. Le copiste glose une ligne de chiffres sur deux, et chaque glose couvre deux lignes. La comparaison ligne à ligne mettait donc une glose en face de la moitié de son texte.
- Calcul après coup sur M, **non décisif** (M grillée) : texte bout à bout, A = 0,696 contre 0,276 pour le meilleur témoin.
- **Correction v2** : comparer le texte mis bout à bout, glose contre déchiffrement, par alignement global de séquences. C'est la correction du défaut constaté, pas un ajustement au résultat : la métrique est définie ci-dessous sans aucun paramètre libre, et elle s'applique à une page que personne n'a vue.

## 1. Clé (condition 3)
Même clé gelée, **aucune modification** : `source-clone-6d4b904/key.tsv` = `verification/key_v1.tsv` de Kvant, SHA-256 `2e8501a9e0fff0acb6497ff5c5a5f504a287cad2d158a37efd7769ec25687aaf` (horodatée RFC 3161 par Kvant le 2026-12-15T15:41:51Z). Le script refuse de tourner si l'empreinte diffère. Aucun code nouveau, aucune valeur probable de NOTES §4 n'entre dans la mesure.

## 2. Portion mesurée (condition 5) : la page entière, sans choix a posteriori
- Fichier mesuré : l'image `R0000913_00191` entière (si c'est une double page, les deux côtés L puis R), telle que servie par le IIIF public de Riksarkivet.
- **Toutes** les lignes de chiffres de l'image, dans l'ordre de lecture, et **toute** la glose écrite au-dessus, dans l'ordre. Aucune ligne n'est choisie ni retirée après ouverture. Ce qui est exclu, fixé ici : la réclame (catchword) en bas de page, et le texte en clair écrit dans les lignes de chiffres (lignes `T`, ignorées des deux côtés, comme en v1).
- Codes illisibles (`?`) et codes absents de la clé : chaîne vide dans le déchiffrement (comme en v1). Passages de glose illisibles (`ILLEG`) : retirés de la glose. Ils comptent donc comme manques et pénalisent A. C'est la règle qui reproduit exactement le calcul après coup de la v1 (vérifié avant ouverture de 00191 : 0,6964 contre 0,2764).
- Page non mesurable : si la longueur médiane (sur les trois lecteurs) du déchiffrement normalisé ou de la glose normalisée est < 200 lettres (par exemple : 00191 sans glose, sans chiffre, ou autre document). Une page non mesurable = **v2 non réussie** ; on clôt.

## 3. Lecture à l'aveugle
Trois sous-agents Opus lisent chacun **toute** l'image 00191, indépendamment, sans recevoir la clé, les lectures, les traductions, NOTES.md, les fiches, les fichiers `aveugle/` de la v1 ni ce protocole au-delà de la consigne de format. Format (celui de la v1) : `# commentaire` (image, côté, ligne), `C<TAB>codes séparés par des espaces` (`?` = nombre illisible), `G<TAB>glose au-dessus de cette ligne` (vide si pas de glose ; `ILLEG` pour un passage illisible), `T<TAB>clair écrit dans la ligne de chiffres`. Réclame en commentaire seulement. Je (agent qui connaît la clé) ne regarde pas l'image avant la fin des trois lectures et ne corrige rien. Les trois sorties sont hachées (SHA-256 dans `aveugle-v2/SHA256SUMS.txt`) avant la mesure. Si un lecteur échoue (sortie vide ou hors format), il est relancé une fois avec la même consigne, avant tout calcul.

## 4. Mesure (une seule) — condition 1 : algorithme et métrique
Script `scripts/mesure_v2.py` (haché), lancé une fois : `python3 -I scripts/mesure_v2.py source-clone-6d4b904/key.tsv RESULTAT-MESURE-V2.json L1.txt L2.txt L3.txt`.
Pour chaque lecteur :
1. D = concaténation, dans l'ordre, des valeurs de la clé pour tous les codes de toutes les lignes `C` ; G = concaténation, dans l'ordre, de toutes les lignes `G`, `ILLEG` retiré.
2. Normalisation (identique à la v1) : minuscules ; ä ö ü å → a o u a ; ß → ss ; v → u ; j, y → i ; décomposition NFKD ; lettres a-z seules ; ii → i (répété).
3. Alignement global caractère à caractère (Needleman-Wunsch à coûts unitaires, c'est-à-dire distance de Levenshtein : substitution 1, insertion 1, suppression 1, égalité 0), programmation dynamique exacte.
4. **A = 1 − lev(D, G) / max(|D|, |G|).**
Valeur observée : **A_obs = médiane des trois A** (un par lecteur).

## 5. Témoins (condition 4)
200 clés aléatoires de même structure, comme en v1 : les 319 valeurs de la clé gelée permutées au hasard entre les 319 codes (même jeu de codes, mêmes valeurs, mêmes vides), graine 20261217 (celle de la v1). Pour chaque témoin k : C_k = médiane, sur les trois lecteurs, de A calculé avec la clé k.

## 6. Critère (condition 2), fixé avant
**Réussite si et seulement si les trois conditions tiennent :**
1. 0 témoin sur 200 avec C_k ≥ A_obs ;
2. A_obs ≥ max(C_k) + 0,30 ;
3. A_obs ≥ 0,60.

Le seuil de 0,85 de la règle permanente : « seuil absolu retiré après l'échec v1, parce qu'une glose qui paraphrase ne peut pas l'atteindre ; la marge sur témoins est inchangée ».

Seuil absolu de remplacement : **0,60**, fixé d'avance. Justification : le calcul après coup de la v1, non décisif, avec exactement cette métrique, donne 0,696 contre 0,276 pour le meilleur témoin. Le copiste paraphrase (« da bin ich » pour « so bin ich » ; « Ew. Kö. Mt. » ou « S: Excl: » pour `517`) et une partie de la glose est illisible. 0,60 laisse environ 0,10 de marge sous le chiffre de la v1 pour la variation d'une page à l'autre, et reste à plus de 0,30 au-dessus des témoins de la v1. Vérification de fonctionnement du script, faite avant le hachage sur la page **00190 déjà grillée** (un lecteur v1 passé trois fois) : A = 0,656 contre 0,278. Ce n'est pas une mesure : la page était déjà vue.
Une seule mesure ; jamais rétroactif ; 00191 est grillée après. Échec ou page non mesurable = clôture de lewenhaupt1707 (HANDOFF), pas de v3.

## 7. Recompte des mots (règle de Daniel, mots sûrs seuls), seulement si la v2 réussit
- Mots candidats : les 22 mots troués de `reading_00185.md` et les 2 de `reading_00183.md`, avec les valeurs probables fixées d'avance au §5 de `PROTOCOLE.md` (inchangées : `682` = werde|wird ; `442` = auch ; `498` = credit ; `197` = mo ; `128` = du ; `561` = herr ; `170` = pi ; `632` = printz|prinz ; `86` = ce ; `469` = brief|ordre|diplom ; `609` = mir ; `172`+`86` = publice ; `104` = gu ; `250` = so ; tache de 00183 = de ; `607` et `290` : pas de valeur fixée).
- Témoins de lecture : les lectures aveugles de la glose déjà faites en v1 (`aveugle/00188.txt`, `00189.txt`, `00190.txt`, hachées dans `aveugle/SHA256SUMS.txt` le 17/12) et les trois lectures de 00191.
- Règle (celle de l'amendement 1, §5 adapté) : un mot devient sûr si la ligne de glose lue à l'aveugle (ou la suivante, si le mot est coupé) contient, comme mot, exactement le mot attendu (clé gelée + valeur fixée, normalisation du §4), entre les mêmes mots voisins que dans la lecture ; et si les codes du mot dans le duplicata sont ceux de l'original, hors positions trouées. Pour 00191 : il faut que 2 lecteurs sur 3 lisent ainsi. Tache de 00183 : code du duplicata `91`, valeur `de` dans la clé, glose « Pferde ».
- Une glose qui donne une autre valeur (cas déjà vus : `682` ≈ will, `442` = allezeit, `632` = Fürst) ou un mot sans valeur fixée ne compte pas. Il est rapporté à part (« contredit » ou « lu par la glose, valeur non prévue »).
- Dénominateur inchangé : 467. Rien n'est écrit dans `key.tsv`.
- Limite dite d'avance : la glose de 00188-00190 a déjà été lue (FICHE-LECTURE-2026-12-17 §4), donc le gain possible venant de ces pages est connu avant la v2 (environ +8 à +10). La v2 décide seulement si la glose du duplicata est bien un déchiffrement par cette clé. Elle ne choisit aucun mot.

## 8. Écarts connus d'avance
- Gel local : le hash de ce protocole n'est pas poussé sur une branche distante (interdit d'écrire sur GitHub dans cette passe) ; un horodatage RFC 3161 de `PROTOCOLE-V2.sha256` est tenté avant le téléchargement et noté dans `GEL-V2.md`.
- Les lecteurs aveugles sont des IA (Opus), comme en v1 et comme les lecteurs du chiffre de 00185.
- La glose de 1707 est indépendante de la clé ; la clé mère vient d'autres lettres (Uppsala F 470) et de 00182-00183 + 00187R.
