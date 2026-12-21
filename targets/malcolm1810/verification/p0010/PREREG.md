# PREREG : mesure du chiffre de Malcolm (Tabriz, 15 juillet 1810, IOR/L/PS/9/67/88) avec la clé de Morier 1808

Rédigé le 22/12/2026, avant tout calcul de K1 et avant tout décodage de P0010 (le fichier est haché dans `PREREG.sha256`).
Rien n'est publié. Les images restent locales ; les transcriptions sont celles des quatre lecteurs aveugles (`../lecture/`), non modifiées.

## 0. Ce qui a été fait avant ce fichier (déclaration)

- Lecture des transcriptions (parseur), statistiques de fréquence des figures sur les pages d'apprentissage, téléchargement du corpus anglais,
  construction du modèle de langue et du dictionnaire (`scripts/build_lm.py`), contrôle d'atteignabilité (§ 7, `sorties/phase0_check.out`).
- Le contrôle d'atteignabilité a décodé avec K0 SEULE deux pages d'APPRENTISSAGE (P0007, P0009), jamais P0010. Résultat : 0,657 / 0,709 (P0007 A/B), 0,680 / 0,680 (P0009 A/B).
- **P0010 n'a été utilisée que pour la taille** : 132 (A) et 133 (B) mots chiffrés, 553 nombres chacun (comptage du parseur). Aucun décodage, aucune statistique de figure.
- Le texte de P0010 a été vu par le lecteur-agent à l'occasion d'un `head` des fichiers de lecture (lignes L01-L30 des deux lecteurs, en tête de session, pour connaître le format). Au cours de cet affichage une lecture « à l'œil » de la ligne L02-L03 (« left in charge of his jewels and treasure ») a été faite mentalement avec K0 sur P0010. **Cet écart est déclaré** : il n'a servi à aucune estimation de figure (K1 est calculée par script, sans P0010), mais il montre que P0010 a été entrevue ; le résultat doit être lu avec cette réserve.

## 1. Portions

- **Tenue à l'écart** : P0010 (f. 5r, ≈ 553 nombres, accord A/B 0,991, pas d'insertion). Jamais utilisée pour estimer des figures ni régler quoi que ce soit.
- **Apprentissage** : P0002, P0003, P0004, P0005, P0006, P0007, P0008, P0009, P0011 (lecteurs A et B ; P0006 et P0011 sont courtes). P0001 et P0012 ne contiennent aucun chiffré.

## 2. Parseur (hash dans § 9)

Chiffré = contenu des ⟦…⟧ ; première lecture de chaque `{a|b}` ; `?` ignoré ; ratures retirées ; insertions interlinéaires/surélevées placées en place ;
le point sépare les mots, la virgule joint ; un mot en clair interrompt le mot chiffré ; un mot chiffré sans point en fin de ligne se poursuit sur la ligne chiffrée suivante.
Nomenclateurs : 8674 et 4087 (aussi lus `86,74` / `40,87` comme mot seul) : exclus. Un mot contenant le numéral 24 serait exclu (aucune occurrence en apprentissage).

## 3. Clés

- **K0 gelée** : `map` de `_shared/cyphersolver/targets/morier1808/key.json` (62 figures ; SHA-256 `270fb39390488181f430d47463c2d9091a9fca3f029a7428aa6a77fefda58466`, le même que dans le PREREG v2 de Morier).
  Les deux figures ajoutées après coup par Morier (88 = z, 94 = e) NE sont PAS dans K0 : elles sont ré-estimées si elles apparaissent à l'apprentissage.
- **K1 = K0 + figures nouvelles** estimées sur l'apprentissage seul, par `scripts/learn_k1.py` :
  - Alphabet normalisé : 24 lettres (i/j et u/v fusionnés) plus NULL (figure sans valeur) ; NULL coûte 2,2 nats par occurrence (coût moyen d'un caractère).
  - Objectif : log-vraisemblance d'un modèle 5-grammes de caractères (Witten-Bell, espace compris), appris sur le corpus figé (§ 5) ; textes décodés des lecteurs A et B ensemble, mots coupés aux points.
  - K0 fixe pour les figures connues ; figures inconnues (3 à 99, hors nomenclateurs) libres.
  - Recuit simulé : 40 redémarrages, graines 20261222 + i (i = 0…39), 3000 pas, température 2,0 → 0,05 (géométrique), puis polissage coordonnée par coordonnée. Meilleur score retenu ; stabilité des valeurs sur les 40 redémarrages publiée.
  - Mots contenant un nombre hors plage 3–99 (non nomenclateur) écartés de l'apprentissage ; une figure jamais vue à l'apprentissage n'a pas de valeur dans K1 (mot compté comme échec à la mesure).
- K1 est gelée par hash dans `GEL.sha256` avant la mesure. Aucun réglage ensuite.

## 4. Mesure (un seul passage, `scripts/measure.py`, graine 20261223)

- K1 appliquée à P0010 telle que chaque lecteur l'a transcrite (A et B séparément, première lecture des `{a|b}`), mots délimités par les points.
- **S_mots** = (mots décodés de ≥ 3 lettres présents dans le dictionnaire figé) / (mots décodés de ≥ 3 lettres, hors nomenclateurs, hors numéral). Une figure absente de K1 donne `?` et le mot échoue. Les lettres nulles sont retirées avant le comptage de la longueur. Normalisation des mots : minuscules, v→u, j→i.
- **Dictionnaire** : mots de ≥ 3 lettres du corpus anglais figé présents ≥ 2 fois, plus les mots du lexique anglais de `_shared/cyphersolver/lang/lexicons/en.json.gz` (≥ 5 occurrences) ; 24 135 entrées ; hash § 9.
- **Sous-score de secours** : log-vraisemblance 5-grammes moyenne par lettre du texte décodé de P0010 (mêmes modèle et corpus ; mots à `?` comptés comme `x`). Publié, non décisif.

## 5. Corpus anglais (figé, hash § 9)

Project Gutenberg #52189 (John Malcolm, *Sketches of Persia*, 1827) et #51819 (J. J. Morier, *A Journey through Persia, Armenia, and Asia Minor, 1808-1809*, éd. 1812), textes complets sans en-tête/pied de licence, plus les sections « Reading » de `reading_18.md` et `reading_21.md` de Morier 1808 (≈ 5 000 lettres, marques retirées). Normalisé : minuscules, v→u, j→i, hors a-z → espace. 1 507 895 lettres, 278 291 mots. Aucun texte de la lettre de Malcolm n'y figure. (Le dossier de Daniel contient très peu d'anglais utilisable, pas de corpus : `lang/` ne contient que des lexiques ; `lm_corpus` n'existe pas dans le dépôt.)
Téléchargements : un dossier neuf par livre, requêtes espacées de ≥ 8 s, `corpus-en/SHA256SUMS-DL`.

## 6. Témoins (200 + 200 par lecteur)

- 200 **clés à table permutée** : les groupes d'homophones de K1 sont conservés, les lettres sont permutées au hasard (permutation uniforme des lettres présentes ; NULL reste NULL).
- 200 **chaînes mélangées** : les nombres de P0010 (de ce lecteur) sont permutés au hasard, le squelette des longueurs de mots étant conservé ; décodés avec K1.
- Même score S_mots (et même sous-score). « Meilleur témoin » = maximum des 400 S_mots du lecteur.

## 7. Critère et contrôle d'atteignabilité

**Critère** : pour CHAQUE lecteur, S_mots ≥ 0,65 ET S_mots ≥ meilleur témoin + 0,30. Sinon la classe est « pas atteint ». Un passage, pas de réglage ensuite.

**Atteignabilité (vérifiée sans le flux chiffré de P0010, `sorties/phase0_check.out`)** :
- Couverture du dictionnaire par les mots EN CLAIR de la lettre (P0001, P0012, pages d'apprentissage) : 0,967.
- Désaccords A/B sur l'apprentissage : nombres 2,00 % (66/3300), séparateurs 3,76 % (124/3300) ; supposé par lecteur : moitié.
- Plafond synthétique (texte clair de la lettre, chiffré avec K0 et les fréquences réelles, erreurs de nombre 1,0 % et de séparateur 1,9 % par lecteur, 100 tirages) : médiane 0,839 [p5 0,815 ; p95 0,864] ; sans erreur 0,949.
- Mesure réelle avec K0 SEULE sur deux pages d'apprentissage : 0,66 à 0,71 (c'est une borne basse : K1 ajoute des figures).
- Témoins sur ces pages (K0, 200 + 200) : clés permutées max 0,157 (p95 ≤ 0,097) ; chaînes mélangées max 0,124. Le meilleur témoin attendu est donc ≈ 0,16, et « + 0,30 » ≈ 0,46 : la condition décisive est le seuil absolu.
- Conclusion : 0,65 est atteignable (plafond 0,84, mesure réelle de bas niveau 0,66–0,71) mais sans grande marge pour les erreurs de séparateur et les coupures du copiste. **Le seuil 0,65 est conservé tel que fixé.** Il n'est pas modifié ensuite.

## 8. Après la mesure (PHASE 3)

Clé complétée sur toutes les pages, lecture consensus A/B, fichier `LECTURE.md` (sûrs / probables {x} / restitués [x] / irrésolus ‹…›), comparaison à Morier. Publication seulement si la clé est validée ET ≥ 95 % des mots lus ; sinon « lecture partielle ». Si la mesure échoue, le dire, sans rien ajuster.

## 9. Hash des intrants (au moment du gel de ce fichier)

| objet | SHA-256 |
|---|---|
| scripts/mlib.py (parseur, LM, décodage, score) | 329fe68dd96f55d3144fdf601f07afba53d482cb2d960f4f9a21a9ffc988c98a |
| scripts/build_lm.py | 4faa4bcc88d260beb8564eb084e3513515a1f2e88c56c89f75bac4339a765f54 |
| scripts/learn_k1.py | cd6251e081be506eb827a65c95463db6b18e3644fa9d77e751f67876cb7baa2e |
| scripts/measure.py | a81e1a8cba2864c51e24d4ff89878bb722cab588dbc2ef9db27abd3a7377649f |
| scripts/phase0_check.py | fb99cd5984a9dc4250bb119680b8a131a8ec3cd63b02208b80cdecdd58a77d4e |
| sorties/dictionnaire.txt | 38f221038315220d5f125f3b8408eef8b7ad3b5d4132b73ea9df01a5875331b6 |
| sorties/lm_corpus.txt | f6f7a283ad9ad1684dec4006edd6952199a56c89576675a95f03036bb251d5e5 |
| morier1808/key.json (K0) | 270fb39390488181f430d47463c2d9091a9fca3f029a7428aa6a77fefda58466 |
| corpus-en/SHA256SUMS-DL | a50d81d116e1c0c06d922cd4c9a20f8e8adf2211a5a214636fd7ae904aa936c3 |
| lecture/H2/lecteurA/P0010.txt | be65b8ce0b8bdbd1645e9a3be1585977d0200996610f1db87922b227a2b2220e |
| lecture/H2/lecteurB/P0010.txt | 2b6c00cb149ce39669408d719b84a7296ec5aadc781c22dc933fae9838ffc71a |

Les transcriptions des pages d'apprentissage sont celles des `SHA256SUMS` des dossiers de lecture (non modifiées).
