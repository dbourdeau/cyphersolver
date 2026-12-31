# Avenant : lecture croisée à l'aveugle de f.29 contre f.28 (AHE 0001/027940, 1/2/1937)
Écrit le 31/12/2026, avant toute ouverture de l'image de f.29 par l'orchestrateur ou un sous-agent de cette passe.

Question : f.28 (télégramme en clair du même jour) est-il le clair du MÊME message que f.29 (chiffré) ?
Hypothèse issue de la PR #5699, non établie à l'aveugle.

## Qui voit quoi
- Orchestrateur : n'ouvre ni f.28 (image ou texte) ni notre lecture de f.29. Il SAIT, par la demande, que 21 groupes sur 22
  étaient décodés et que 15 mots sur 17 suivaient f.28 ; il ne connaît aucun mot.
- Copistes 1 (Opus) et 2 (Sonnet) : images de f.29 seulement, copie des groupes. Arbitre (Opus) : images et les deux copies.
- Lecteur (Opus, agent frais) : copie arbitrée, images de f.29, dossier lizaso1937 tel que publié sur origin/main. Ni f.28, ni nos passes.
- Juges 1 (Opus) et 2 (Sonnet) : deux listes de mots MÉLANGÉES (f.29 lu ; f.28 + 10 leurres), sans l'ordre.
  Les listes sont fabriquées par script ; l'orchestrateur ne les lit pas.
- L'accès aux autres fichiers est interdit par consigne et déclaré par chaque agent ; ce n'est pas un blocage technique.

## Unité
Un « mot » = une entrée de la lecture du lecteur : un groupe de dictionnaire avec ses groupes de grammaire, ou les groupes de lettres
d'un mot épelé. Les mots en clair du formulaire ne comptent pas. Un trou reste au dénominateur. n = nombre de mots, trous compris.

## Mesure (une seule)
Chaque juge dit, pour chaque mot de f.29, quels mots de la liste f.28 lui sont compatibles (même mot, forme fléchie, ou même famille et
même sens ; pas les synonymes). Le script remet l'ordre et cherche le plus long appariement un à un qui respecte l'ordre des deux textes.
Accord = mots appariés / n. Témoins : le même calcul sur 200 permutations de l'ordre des mots de f.29 (graine 20261231).
Réussite d'un juge : accord >= 0,85 ET accord >= meilleur témoin + 0,30. LE PLUS BAS DES DEUX JUGES COMPTE : les deux doivent réussir.
Leurres appariés : rapportés, sans seuil. Réponse vide ou inutilisable : UNE relance, dite ; ensuite, échec.

## Comptes
- Strict : mots lus par la clé publiée seule (statut « oui » du lecteur, fixé avant tout contact avec f.28) / n.
- Règle #4889 : seulement si la mesure réussit ; mots appariés à f.28 pour LES DEUX juges (appariement sur les paires communes) / n.
  Un trou n'est jamais rempli par f.28 dans ce compte. L'union strict + appariés est donnée à titre d'information.
- Les deux comptes sont aussi donnés en groupes chiffrés. Le compte strict accompagne toujours l'autre.
- Seuil : « lu » seulement si la mesure réussit ET compte #4889 >= 95 % des mots. Sinon : « décodé, non compté comme lu ».

## Issue
Échec = publié comme échec, sans second essai ni changement de seuil. La copie arbitrée est comparée à groups.tsv de 2d4df2fcccf par un
script qui n'affiche que les écarts de chiffres (contrôle de copie ; aucune correction après coup de la lecture).
Lectures et jugements par des modèles Claude ; aucune relecture humaine.
