# PREREG v172 — télégramme du 28/4/1863 (Wien 1704, vue 172), décodage à trous (22/12/2026)
Écrit et haché AVANT de préparer les feuilles, de calculer un score ou de lancer un lecteur. Gel LOCAL seulement.
**Déjà vu par l'opérateur (un modèle, Claude)** : la sortie brute de v172 avec la clé étendue (51/79), la date, les correspondants, la dépêche du 30/4 (affaire du trône grec). L'opérateur ne propose donc aucun mot : seuls les lecteurs proposent, seule la règle classe.
## Matière
- Groupes : transcriptions.json, 1704_v172, 79 groupes, deux lecteurs d'images d'accord sur 79/79.
- Clé : ../table-finale.json (489 valeurs, SHA 1be8cc04…) ; 38 positions viennent de la clé mesurée (364, SHA 9bc00500…), 13 de valeurs ajoutées après, non mesurées.
## T1 — la sortie ressemble-t-elle à du français ? (sans lecteur)
Modèle : 5-grammes de caractères (espaces ôtés), lissage par repli additif 0,1, corpus français du dépôt (lang/corpora/fr-*.txt). Score = log10 P moyen par lettre sur les suites d'au moins 2 valeurs contiguës (un trou coupe). Témoins : 5000 clés, les 489 valeurs permutées entre leurs groupes, graine 17201. Réussite : p <= 0,001. Secondaire, non décisif : même calcul avec les seules 364 valeurs mesurées.
## Lecteurs
Deux sous-agents neufs, modèles différents (Opus, Sonnet), consigne identique, sans outil. Chacun reçoit 4 feuilles dans un ordre tiré au sort (graine 17202), sans dire qu'il y a des témoins ni une pièce connue, sans date, cote, sujet, langue, nom ni hypothèse :
- R : v172, clé réelle ; D1, D2 : v172, deux clés permutées (graines 17203, 17204), mêmes trous ;
- E (étalon) : télégramme 340 (15/7/1866, clair d'époque connu = 338), clé mesurée de 364, qui n'a rien pris à cette pièce ; un groupe où les passes A et B diffèrent est un trou.
Trou = ‹lettre›, même lettre pour un même groupe ; le nombre n'est pas donné.
Rendu : pour chaque position, le texte de la position et le mot entier dont elle fait partie ; « _ » si non lu.
## Règle (positions de R)
- SÛR : valeur S de la clé mesurée (364) ET les deux lecteurs gardent cette valeur ET donnent le même mot entier.
- PROBABLE : les deux lecteurs donnent le même texte et le même mot, mais la valeur est P, ou non mesurée, ou corrigée ; ou c'est un trou (mot deviné) et les deux conditions E ci-dessous tiennent. **Un mot deviné n'est jamais SÛR**, et un mot qui contient une position devinée non plus.
- OUVERT : tout le reste.
Conditions E pour admettre les trous devinés comme PROBABLES : (1) sur E, au moins 5 trous devinés pareil par les deux lecteurs, dont >= 0,80 justes (le texte se trouve dans le clair entre les valeurs connues voisines) ; (2) sur R, le nombre de trous devinés pareil dépasse celui de D1 et de D2. Sinon tous les trous restent OUVERTS et leurs propositions ne sont pas publiées comme lecture.
Comparaison sans accents, casse ni ponctuation.
## Annonce
SÛR + PROBABLE >= 95 % des 79 positions : « lu ». Sinon « lu en partie » SEULEMENT si T1 réussit ET s'il existe une suite d'au moins 8 positions sans OUVERT ; sinon « NON LU, trop de trous ». Chiffres donnés dans tous les cas. Une seule passe ; pas de second tirage de lecteurs.
