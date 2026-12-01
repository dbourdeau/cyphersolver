# PREREG — mornay1593, suite 1595-98 : clés de la PR #1044 sur les chiffres de Duplessis à sa femme

Rédigé le 29/11/2026, AVANT toute application d'une clé aux suites d'essai. Gel : MANIFEST.sha256 (même dossier).

## 1. Objet
La PR #1044 (Shawn Grening, `sgrening`, à partir des deux mots probables d'Andrew Beling, PR #449) lit deux tables
« une figure 1-10 par lettre, deux lettres par groupe » :
- clé A (`key_A_lomenie1595.tsv`) : alphabet replié, Loménie → Duplessis, 24/2/1595 (13 passages sur 15 exacts) ;
- clé B (`key_B_duplessis1597.tsv`) : alphabet dans l'ordre, a = 7, Duplessis → Cargroy, 19/1/1597 (6 sur 8 exacts).
Copiées de la tête de la PR, commit `6d26e85f53cba1dd5ac9331f95267c03a77c179f`, sans modification.
Question : l'une ou l'autre s'applique-t-elle aux chiffres de Duplessis à sa femme de 1595 à 1598 (même volume
et volumes suivants), jamais mesurés ? (Grening : clé A « ne donne pas de mots » sur janvier 1597, regardé, non compté ;
Sep 1597-1599 « non essayé ».)

## 2. Matériel d'essai (gelé)
`TRANSCRIPTION-AVEUGLE.tsv` : transcription en aveugle, faite le 29/11 par un agent qui n'a lu que les 8 images de page
(archive.org, édition 1824-25, domaine public) ; contrôlée ensuite sur image par moi pour T1 (93, non 98) et T12-T15.
`test_runs.tsv` en est tiré mécaniquement : T1 (vol. 6 CIX, févr. 1595), T3-T5 (vol. 7 LXVII, janv. 1597),
T6-T11 (vol. 7, sept.-oct. 1597), T12-T15 (vol. 8 LXXV p. 183, mars 1598, **pas encore transcrit ailleurs**),
T16-T24 (vol. 8, mars-avril 1598). T2 (= C8 à Cargroy, déjà lu « Monbarot ») est exclu.
Concordance avec les transcriptions existantes (Bourdeau `lomenie1595.txt` D1 et `duplessis1597.txt` W1-W3 ;
Beling `v7v8_figures.tsv` M1-M15) : identique groupe pour groupe (vérifié avant gel). Doute signalé : T8 « 99 22 »
sans point entre les deux (gardé en deux groupes).

## 3. Règles d'application (celles de la PR, `check_reading.py`)
- Un groupe se coupe en figures : « 10 » = une figure, tout autre chiffre = une figure ; un **0 isolé** (40, 60, 80,
  130, 160, 201…) n'a pas de valeur dans ces tables → figure sans valeur (coupe les mots).
- Les lettres imprimées parmi les chiffres (e, v, tr, pt, f, T) coupent la suite et ne sont pas comptées.
- i/j et u/v confondus ; accents retirés.

## 4. Mesure (une seule, script `measure.py`)
- **Couverture lexicale** = part des figures couvertes par une suite de mots non chevauchants du lexique, chaque figure
  pouvant prendre n'importe laquelle de ses lettres (programmation dynamique, maximum).
- Lexique : `lexique_fr.json.gz` (cyphersolver `lang/lexicons/fr.json.gz`, origin/main `d51449e7`), mots de
  **5 lettres ou plus**, fréquence ≥ 5.
- Choix des 5 lettres fait AVANT la mesure, sur les passages de référence seulement (`PUISSANCE-REF.txt`) : avec les mots
  courts, une table à 2-3 lettres par figure couvre presque tout (clé A sur Loménie 0,977, meilleur témoin 0,960 : aucun
  pouvoir) ; avec ≥ 5 lettres, la vraie clé sur son propre texte dépasse le meilleur de 200 témoins de 0,38 (A et B).
- **L** = couverture de la clé sur l'ensemble des suites d'essai.
- **R** = couverture de la même clé sur ses propres passages (A : L1-L15 de Loménie ; B : C1-C8 à Cargroy) — référence
  interne, A : 0,790 ; B : 0,716.
- **Témoins** : 200 clés mélangées (graines 1-200 ; les figures de la clé permutées entre les lettres), même mesure ;
  on retient le meilleur.
- **Critère (pour chaque clé)** : PASSE si L ≥ meilleur témoin + 0,30 ET L ≥ 0,85 × R. Sinon ÉCHEC.
- Une seule exécution ; le script refuse de tourner si une empreinte diffère du manifeste ou si la mesure a déjà eu lieu.
- Rapporté aussi (non décisif) : nombre de groupes sans valeur par la règle, couverture par suite.

## 5. Puissance attendue (écrite avant)
Faible : 135 groupes environ, dont beaucoup de codes de noms à 2-4 groupes (81 63, 40 9 64 33…) où un mot de 5 lettres
est rare. Un échec ne prouvera pas qu'aucune table 1-10 n'existe ; un succès devra être confirmé par la lecture.

## 6. Après la mesure
Lecture par le sens, quel que soit le verdict, sans changer la clé ; décompte des mots : sûr / {probable} / [restitué] /
‹irrésolu›. Seuil de Daniel : 95 % sur ≥ 300 caractères.
