# PREREG — R1895 v2 × table fusionnée inv. 346 v1 (FR N24 + NL A5) — une seule passe

Rédigé le 01/12/2026 (Claude Opus) APRÈS le calcul de couverture (groupes seulement, aucune valeur appliquée) et AVANT toute
application de valeurs à R1895. Haché (PREREG-R1895-v3.sha256) avant le script d'application.

## Entrées gelées / figées
- `R1895-chiffre-v2.txt` : sha256 9ece957c…e5e78d31 (385 groupes ; 2 groupes biffés ignorés).
- `../table-346-v1.tsv` : sha256 d0007940…2d45cc (526 groupes ; colonnes FR et NL séparées).
- `../A5/table-NL-v1.tsv` : sha256 371294ec…3caa3334 (267 entrées, 45 sûres, 70 probables, 152 douteuses).
Aucune de ces tables ne sera modifiée entre ce PREREG et le RESULTAT. Pas de seconde passe sur les mêmes tables.

## Déjà connu (déclaré)
- Couverture mesurée (sans valeurs) : 160/385 groupes (41,6 %) en chiffres + marque dans la table fusionnée, dont 111 (28,8 %)
  sûr/probable ; partie NL seule 127 (33,0 %).
- Contexte connu par le clair de fin de R1895 (Pera, 10/07/1799) : départ forcé, route d'Andrinople impraticable, passage par la mer
  Noire vers Varna sur un transport russe offert par l'envoyé de Russie ; lettre antérieure du 25 juin.
- Je n'ai regardé aucune valeur dans R1895 ; j'ai seulement vu, en transcrivant, les groupes 432= (indicatif) en c01 et des
  fréquences (219x ×6, 880x ×5, 740x ×6, 733" ×5, 39~ ×3). Avec la table NL : 740x = te, 39~ = dat, 219x = gen (déduit de A5, déclaré).

## Règle d'application (mécanique, unique)
Pour chaque groupe (chiffres + marque) : valeur NL si présente (la plus sûre ; à certitude égale, la plus attestée), sinon valeur FR ;
une valeur douteuse est suffixée « ? » ; collisions écrites v1/v2. Groupe absent : « · ». Indicatif 432= : [ind].
Aucune correction manuelle dans le texte produit (`R1895-application-v3.txt`). Les lectures proposées ensuite sont rapportées À PART
et marquées {probable}.

## Mesures prédéclarées
- M1 (rappel, non décisive) : couverture 41,6 %.
- M2 — **suites lisibles** : suites de ≥ 4 groupes consécutifs tous couverts. Pour chacune, je dis si elle donne du néerlandais
  grammatical (mots entiers, ou syllabes qui se combinent en mots existants, dans un ordre syntaxique possible), sans réarranger.
  - **Lecture partielle établie** : ≥ 5 suites lisibles, dont ≥ 2 contenant un nom propre/mot de code cohérent avec le contexte de
    juillet 1799 (Porte, Engelschen, Russen/Rusland, Fransche, Bataafsche Republiek, Varna, Andrinopel, Envoyé, Gezant…).
  - **Indice** : 1 à 4 suites lisibles.
  - **Échec** : 0 suite lisible → la table A5 ne transfère pas à R1895 (autre table, ou mauvais alignement A5).
- M3 — **contrôle de hasard** : même calcul de suites sur R1895 décalé d'un groupe (valeur du groupe i+1 mise en position i) ;
  le nombre de suites « grammaticales » doit y être nettement plus faible (je les juge avec le même critère et je le rapporte).
- Seuil de publication : sous 95 % lu par le sens, R1895 reste une **lecture partielle** ; aucune publication ni envoi.
