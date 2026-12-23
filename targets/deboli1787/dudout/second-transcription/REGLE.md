# Règle deboli1787-L2 — fixée le 23/12/2026 13:10 CET, avant toute copie et toute comparaison

Score déjà connu : oui (mesure déclarée : 5 499 / 7 040 mots sûrs, 78,1 % ; elle ne change pas). Tout nouveau chiffre est dit « après seconde transcription ».
Auteur de la règle : a vu l'ancienne lecture de p13 et g3 (fichiers publiés) avant de l'écrire, et y a remarqué des syllabes décodées qui se joignent en mots sans changer un chiffre ; il n'est donc pas le copiste.

## Pièces
Les six sans clair connu : p13, p21, p28, p33, g1, g3 (AGAD, Zbiór Popielów, sygn. 3). Avant : 1 577 mots, 1 232 sûrs. Les clairs AKP 269 et les trois paires de 1786 restent fermés.

## Étape 1, copie
Trois sous-agents ; ils ne voient que des bandes d'image et une notice de forme ; ni clé, ni ancienne copie, ni lecture, ni titre. Copies hachées avant comparaison.

## Étape 2, comparaison et arbitrage
Alignement par ligne (difflib sur groupes). Différence de pure notation (lettre souscrite absente/présente, ½, x) = désaccord aussi. Chaque désaccord est tranché sur image seule par un arbitre qui voit les deux leçons sous les lettres P et Q, dans un ordre tiré au sort (graine 20261223), sans savoir laquelle est l'ancienne, sans clé ni décodage. Réponses : P, Q, autre (l'écrire) ou indécis. Indécis = ancienne leçon gardée avec « ? » ; un groupe « ? » ne donne jamais un mot sûr. Les chiffres tranchés par les planches de Brice (Z3G : g1 1767 et 1756 ; Z3c : p33 115L.24 1910, 115L.25 1658, 115R.06 360) priment et ne sont pas arbitrés.

## Étape 3, clé
Clé 444 v3, inchangée. Aucune valeur corrigée par le sens. Aucun chiffre corrigé par le sens.

## Étape 4, deux lectures
Deux lecteurs lisent séparément le décodage de la transcription arbitrée : L1 (l'auteur de la règle) et L2 (un sous-agent qui ne voit ni l'ancienne lecture ni L1).
Un mot est SÛR chez un lecteur si : (a) tous ses groupes sont décodés par la clé, sans « ? » ; (b) il s'obtient en joignant les valeurs dans l'ordre, avec seulement la terminaison offerte par l'entrée ou le retranchement −n écrit ; (c) c'est un mot polonais (ou un nom, ou un mot étranger) attesté dans la graphie du temps ; (d) il convient à la phrase. Une lettre de trop ou de moins, un nom propre non vérifié, une phrase qui ne se construit pas = {probable} au mieux. Restitution = [ ]. Reste = ‹ ›, une syllabe ou valeur isolée par ‹ ›.

## Étape 5, compte
Mots comptés par `count.py` (inchangé, celui du 06/11/2026) : la ponctuation ne compte pas.
Lecture finale : mot sûr seulement s'il est identique et sûr dans L1 ET L2 (casse et i/y/j indifférents) ; sûr chez un seul, ou probable chez les deux avec le même mot = {probable} ; autrement ‹valeurs décodées›, une paire de ‹ › par groupe non ponctuation.
Trois chiffres rendus, par pièce et au total :
 C1 = ancienne lecture ; C2 = lecture finale ; et la part du gain due à la copie : mots sûrs nouveaux qui contiennent un groupe changé à l'étape 2, contre mots sûrs nouveaux dont aucun groupe n'a changé (jonction de syllabes).
Le dénominateur change quand des syllabes se joignent : les deux dénominateurs sont donnés, ainsi que la part des groupes (hors ponctuation et nuls) contenus dans des mots sûrs de C2.
Pas de seuil de réussite ; les pièces restent « read in part » sous 95 %. Le test de la clé (0,837 pour 0,90) reste échoué. Si C2 < C1 pour une pièce, on le publie tel quel.
