# ADDENDUM — planche aveugle chauni-0212 (P.65.27.1, « Chauni », sept. 1567) — dépouillement du 2026-12-02 23:17:24 CET
Claude Opus 5.5 (sous-agent), pour Brice Dudout. Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan. 🔴 Images privées.
Nom du fichier : la règle prévoyait `ADDENDUM-PLANCHE-0212.md` ; nom retenu à la demande de l'orchestrateur : `ADDENDUM-PLANCHE-CHAUNI-0212.md` (écart de nom seulement).
Aucun fichier gelé modifié (RELEVE, RELEVE-BIS, ADDENDUM-BIS, KEY-v1, FICHE-v3). Une seule mesure : aucune seconde planche sur ces positions.

## Vérifications préalables
- Règle : planche-0212/REGLE-SELECTION.md, sha256 efa4f49e…3f98cc = ligne v2 de REGLE-SELECTION-v2.sha256 (« haché 2026-12-02 20:39:05 CET, v2 avant toute réponse ») → **conforme**. La clé privée recopie le même bloc de hachage.
- Réponses : _planches-reponses/reponses-chauni-0212.json (export 2026-12-02T22:15:40Z, sha256 63536274970932f7ad072a67971586f7dea07ac853df78149a64751a7ac5b1ac), conforme à la dictée de l'orchestrateur.
- Clé privée : SPOF_2 …/planches-prive/chauni-0212/cle-PRIVEE-chauni-0212.json (sha256 c1b15a8a730ed30a9d024cef8d6ee173692852ceb9f7d77c5ffc9714d0e569e6).
- Correspondance : choix → formes[choix]['forme'], rien d'autre.

## Contrôles cachés (seuil : ≥ 2 manqués → planche non utilisée ; 1 manqué → confirmations seulement)
| q | code | position | choix | forme | attendu | résultat |
|---|---|---|---|---|---|---|
| q01 | K1 | R33 n°8, 8 de « executee » | forme 3 | 8 | 8 | ✅ |
| q02 | K3 | R35 n°2, w de « ieune » | forme 2 | w | w | ✅ |
| q03 | K2 | R39 n°10, oo de « moys » | forme 1 | oo | oo | ✅ |
**3/3 réussis → planche utilisée en entier.**

## Cibles (effets écrits d'avance, appliqués tels quels)
| q | code | position | choix | forme | remarque de Brice | effet | Δ |
|---|---|---|---|---|---|---|---|
| q04 | T3 | R34 n°5 (‹pour rail ei›) | forme 1 | inf (b) | « forme 1 et 2 semblent être les mêmes mais variantes » | forme 1 = inf (b), forme 2 = ow (b) : **même valeur b** → la remarque ne change rien, le choix vaut. ‹ei› lu « bi[en] » (« pourra il bi[en] cela porter ») | **+1** |
| q05 | T1 | R28 n°1 | aucune / autre forme | — | — | indécis → lecture actuelle gardée ({Lors}, déjà compté) | 0 |
| q06 | T2 | R31 n°28 (‹orus le ruif›) | forme 2 | inf (b) | « forme 2 et 3 sont des variantes » | forme 2 = inf (b), forme 3 = ow (b) : **même valeur b** → choix concluant. ‹orus› ‹ruif› lus « **brusler vif** » (« que l'on me deust brusler vif tout à l'heure ») | **+2** |
| q07 | T4 | V02 n°1 (« XX? », grand signe) | aucune / autre forme | — | — | indécis → inchangé (‹?› reste ‹irrésolu›) | 0 |

Notes (sans effet sur le compte) :
- Les deux remarques de variantes portent sur des paires inf/ow, toutes deux = b dans la clé de famille (Fourquevaux v2) : aucune question non concluante. Elles vont dans le sens de la clé (∞ couché et boucle couchée = un même b).
- T1 : Brice n'a pas reconnu Q parmi Q / 8 / XX. La règle garde {Lors} (indécis = lecture actuelle), mais cette position n'est **pas confirmée** par la planche ; elle reste {probable}. Idem T4 : aucune des formes proposées ; le grand signe de V02 reste ‹?›.

## Nouveau compte (décompte approché, comme la FICHE)
| | FICHE-v3 | après planche 0212 |
|---|---|---|
| Mots chiffrés | ≈ 280 | ≈ 280 |
| ‹irrésolus› | ≈ 28 | **≈ 25** |
| Lu par le sens (sûr + {probable} + [restitué]) | ≈ 252 (≈ 90,0 %) | **≈ 255/280 ≈ 91,1 %** |
Répartition des 3 mots gagnés : « brusler », « vif » → **{probable}** (valeur b sûre par la clé de famille, coupe des mots par le sens sur une seule réponse) ; « {bi}[en] » → **[restitué]** (fin restituée). Aucun mot ne passe en sûr ; aucun ne redevient ‹irrésolu›. FICHE-v3 ne détaille pas sûr / {probable} / [restitué] séparément : seuls les écarts sont donnés.
**Seuil 95 % (266/280) non atteint** → statut inchangé : *read in part*. Il manque ≈ 11 mots.

## Ce qu'il faudrait modifier (rien posté, rien modifié)
FICHE-LECTURE-v3.md (ne pas la réécrire : faire une v4 ou renvoyer à cet addendum) :
- R31 : « que l'on me deust ‹orus le ruif› tout à l'heure » → « que l'on me deust {brusler} {vif} tout à l'heure ».
- R34 : « demanda ‹pour rail ei›[quoy] cela pouvoit porter » → « demanda pourra il {bi}[en] cela porter » (forme écrite par la règle).
- Table : ‹irrésolus› ≈ 28 → ≈ 25 ; lu ≈ 90 % → ≈ 91 % (≈ 255/280) ; liste « Restent » : retirer R31 et R34 ; garder R28-R29, V01-V07 (V02 inclus), V12 ; noter R28 n°1 et V02 n°1 « non confirmés par planche ».
PR #1171 (targets/chauni1567/, à faire par l'orchestrateur, pas ici) :
- reading.md l. 25 et 27 : mêmes remplacements (R31, R34) ; l. 62 : « about 28 unresolved → about 90 % (about 252/280) » → « about 25 unresolved → about 91 % (about 255/280) ».
- NOTES.md l. 3 et 76 : 90 % → 91 %, 28 → 25 ; l. 94 (Remaining gaps) : retirer R31 et R34 ; ajouter une ligne « checked: blind sign plate chauni-0212 (3/3 hidden controls) ».
- profile.json : fraction_read 0.9 → 0.91 ; fraction_read_source (28 → 25, 252 → 255) ; read_share (l. 203) 0.9 → 0.91 ; textes « about 90 % » (l. 139, 205, 231). Statut et classe inchangés (read in part).
