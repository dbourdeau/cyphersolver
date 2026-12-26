# Protocole : Wien 215, 226, 227 relus avec la clé étendue (écrit le 26/12/2026, avant tout comptage et avant d'ouvrir les vues 227/096 à 124)

## Déjà vu au moment d'écrire
- Les huit copies d'octobre et novembre 2026 (215/67-68, 154-160 ; 226/4-34 ; 227/9-95), décodées une fois à l'écran avec les deux clés. Des mots nouveaux sautent aux yeux (« j'envoyerai un courrier », « prétentions », « possible »). Aucun compte fait.
- Ces copies ont servi à bâtir la clé K6, et les valeurs ajoutées en 1735 y ont été essayées en bloc (épreuve 3 de moermann1735). La relecture n'est donc PAS un contrôle indépendant de la clé.
- Vues 227/096, 097, 098, 099, 107, 113, 116, 118, 121 à 124 : sur le disque depuis octobre et novembre, jamais copiées ; aucune n'a servi à K6 ni aux ajouts. Non regardées à cette heure.

## Partie 1 : compte avant et après, mêmes copies, même découpage en mots
- Un mot chiffré = une suite de nombres qui forme un mot (nulles rattachées au voisin, non comptées). Exclus : gloses, passages biffés, code entre /:* et :/, clair.
- Le découpage et le sens sont fixés une seule fois, dans un fichier ; un programme compte avec chaque clé.
- Sûr : toutes les valeurs du mot sont de cote A ou B dans la clé comptée ET le sens tient. Probable : valeurs toutes connues, au moins une de cote C ou D, et le sens tient. Faible : un nombre du mot reste sans valeur mais le mot se laisse suppléer. Ouvert : le reste.
- Avant : K6 (cote sûr = A, probable = B, restitué et hypothèse = C/D). Après : clé de moermann1735 (285 entrées). La règle est la même des deux côtés ; aucune cote n'est relevée à cause de cette relecture.
- Un mot de valeur changée entre K6 et la clé étendue est listé comme contradiction ou correction.

## Partie 2 : contrôle sur des vues jamais copiées (227/096 à 124, celles qui portent le grand code français)
- Deux copies : A (ce fil) et B (un autre agent, sans clé ni lecture). Désaccords revus sur l'image et comptés. Une vue en clair, glosée ou d'un autre code est écartée, et c'est dit.
- Clés gelées avant d'ouvrir ces vues : K6, clé étendue, et valeurs nouvelles proposées par la partie 1 (additions-2.tsv).
- Score : log-vraisemblance par lettre, modèle d'ordre 5 et corpus français de moermann1735 (même programme). Une seule mesure.
  - 2a. Clé étendue contre 2000 clés mélangées par série. Réussite : rang 1 et z >= 3.
  - 2b. Valeurs ajoutées en 1735 (cote probable) seules mélangées entre elles, K7 fixe. Réussite : rang <= 1 % et z >= 3.
  - 2c. Valeurs nouvelles de la partie 1 seules mélangées, clé étendue fixe. Même seuil. Si moins de 20 places : rapporté, non décisif.
- Une réussite dit que les valeurs passent, pas que les lettres sont lues.

## Lecture
Partielle dans tous les cas sous 95 %. Jamais de mot de nouveauté absolue, jamais « résolu ».
