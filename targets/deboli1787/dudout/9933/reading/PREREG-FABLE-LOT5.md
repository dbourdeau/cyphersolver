# PREREG-FABLE-LOT5 — deboli-1786, table 9933 : mesure unique de la proposition Fable 5.2 (lot 5)

Écrit le 2026-11-11 (fil 🔓, agent Opus 5.5) AVANT toute mesure sur la réserve, puis figé par SHA-256 (PREREG-FABLE-LOT5.sha256).
Fable propose, nous mesurons. Rien n'est publié, aucune PR, aucun mail.

## 1. Objet figé
- Clé : `KEY-PROPOSAL.tsv` du run Fable 20261111-144808 (1 513 entrées, 42 nuls en liste close), SHA `bbe59468…3b73`
  (contrôlé OK contre SHA256.txt de Fable). Appliquée telle quelle. Pas de `KEY-PROPOSAL-large.tsv` (Fable la donne « pour la lecture »).
- Instrument : `mesure9933_v3.py` de Fable, SHA `d6e3bfdf…5d02` (contrôlé OK), appliqué tel quel comme le prompt l'avait promis,
  options par défaut (règle « 5 » active, barrés retirés, graine des témoins 20261106), **200 clés mélangées** par pièce.
  Lu avant la mesure : DP exacte sans bande, dénominateur = tous les mots du clair, queue du chiffré sans clair libre et affichée,
  groupe sauté au coût 2,5 (ne crée pas de mot lu), aucune tolérance en lecture stricte. Je n'y vois pas de biais favorable au-delà
  de ceux déclarés ; la lecture « large » est indicative seulement.
- Étalonnage fait avant le gel, sur l'apprentissage seulement (Z3-43, pièce envoyée à Fable) : la clé sur sa propre pièce donne
  S 0,759, caractères 0,725 — reproduit l'« en échantillon » annoncé par Fable (0,76-0,84) : l'outil tourne comme décrit.
  Validation croisée annoncée par Fable (non refaite) : 4 pièces mesurables S 0,636-0,735 (ensemble 0,689), caractères 0,585-0,656.

## 2. Réserve (non envoyée à Fable ; VERIF-portions : 0 fuite de 8-grammes de groupes / 7-grammes du clair)
| pièce | chiffré | clair d'époque (AKP 269) |
|---|---|---|
| Z3-48 (30/11/1787) | `clairs-269/learn/z3_48_chiffre.txt` `0a5718f8…4acc` | `clairs-269/learn/z3_48_clair.txt` `f8d30bc5…ecb8` |
| Z3-53 (18/12/1787) | `clairs-269/learn/z3_53_chiffre_R2.txt` `b219b687…598f` | `clairs-269/learn/z3_53_clair.txt` `dcae1b7e…68cb` |
Hachés identiques au 05/11 (SHA256-lot3/lot4). Note d'honnêteté : ces deux pièces ont servi à l'apprentissage Opus (GEL9933) ;
elles sont neuves pour Fable seulement. La clé GEL9933 ne sera PAS mesurée sur elles (en échantillon).
Z3-53 : le clair ne couvre qu'un préfixe du chiffré ; la queue sans clair est libre dans v3 et ne compte pas.

## 3. Critère principal : exactitude face au clair d'époque
S = part des mots du clair lus strictement (v3) ; C = part des caractères justes (strict) ; marge = S − max(S des 200 témoins).
- **VALIDÉ** : S ≥ 0,85 sur chaque pièce ET marge ≥ 0,30 sur chaque pièce.
- **PARTIEL** : non validé ET marge ≥ 0,30 sur chaque pièce ET S ensemble (Σ lus / Σ mots) ≥ 0,60 ET C ensemble (pondéré par
  caractères) ≥ 0,55. Seuils 0,60 / 0,55 étalonnés sur la validation croisée de Fable (ensemble 0,689 / ≈ 0,63), un peu en dessous
  pour admettre la variance d'une pièce neuve ; même niveau que le PARTIEL du fil 3865 (R4).
- **ÉCHEC** : sinon.
Indicatifs, sans effet sur le verdict : couverture, lecture large et ses témoins, sauts, queue.

## 4. Une seule mesure
Une commande par pièce, sortie copiée telle quelle :
`python3 mesure9933_v3.py KEY-PROPOSAL.tsv <chiffré> <clair> 200` → `MESURE-FABLE-LOT5-Z3-48.out`, `MESURE-FABLE-LOT5-Z3-53.out`.
Aucune retouche de clé, d'outil ou de seuil après coup ; toute clé ultérieure ne pourra plus être validée sur Z3-48/Z3-53.

## 5. Après la mesure
- VALIDÉ ou PARTIEL : décompte de lecture par `lecture_fable_lot5.py` (haché ici ; classes sûr / probable / restitué / irrésolu
  définies dans son en-tête, d'après l'alignement v3 seul) ; règle de Daniel : sûrs + probables ≥ 95 % des mots ; fiche
  `FICHE-LECTURE-FABLE-LOT5.md` (le clair d'époque n'y est pas recopié au-delà d'exemples de mots ; aucune image).
- ÉCHEC : conclusion dans `ESSAI-OPUS.md` (ajout), HANDOFF (ajout).
