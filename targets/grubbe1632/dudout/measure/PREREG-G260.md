# PREREG-G260 — Grubbe 30 oct. 1632 : clé des gloses de 259 appliquée au double 260 (02/12/2026, fil 🔓, agent Opus 5.5, sans API ni navigateur)

Gelé (sha256 dans HASHES-PREREG-G260.sha256, horodatage freetsa) AVANT toute application d'une clé à 260.
Une seule exécution de `measure_g260.py`, sortie → MESURE-G260.txt.

## Ce qui est gelé
- `TRANS-260.json` : transcription de 260, chiffres seulement (gelée et horodatée avant : HASHES-TRANS-260.sha256, freetsa 15:03:59 GMT).
- `GLOSS-259.json` : gloses d'époque de 259 (rangées 0-2), code par code, avec degré de certitude.
- `KEY-G259.json` : 28 codes, tirés UNIQUEMENT de GLOSS-259 (majorité des gloses ; å, ä → a). Source de chaque entrée citée
  (rangée, position, lecture). Exclus : 1253 (glose de mot « Gallits? »), rr (glose illisible), insertion « 31 ».
  La clé de Salvius 1633 n'y entre pas : elle reste une hypothèse à part, non consultée (fichier non ouvert).

## Ce que j'ai vu avant ce gel (déclaration)
- ADDENDUM-S §3 (liste d'une vingtaine de gloses de 259 lues par l'agent précédent avec la clé de Salvius en tête) ; la
  transcription API du 13/11 de 259/260 (affichée avant ma transcription : ma lecture de 260 n'est donc pas aveugle à elle ;
  après écriture et avant hachage, j'ai comparé : 3 écarts, aucune modification).
- 260 n'a été déchiffré avec aucune clé. Je n'ai pas ouvert le fichier de la clé de Salvius.
- Constat en lisant 259 : à 5 endroits du passage glosé, 259 porte un autre code que 260 (259 42/85/14/45/42 contre
  260 72/75/17/75/72). Soit la main de 259 fait parfois le 7 comme un 4 ou un 8, soit 260 est un second chiffrement avec
  d'autres homophones. Non tranché ; la clé garde les codes de 259 tels que lus ; ces positions comptent comme non couvertes
  ou en désaccord (pénalisant).

## Mesure (une seule)
- Passage de 260 = lignes 1, 2, 3 et les 8 premiers groupes de la ligne 4 de TRANS-260 (52 groupes : « 72 27 … 72 32 72 15 »),
  même passage que les rangées glosées 0-2 de 259. Groupes lettres seulement (entiers < 100) ; nomenclateurs et rr écartés.
- D = déchiffrement du passage par KEY-G259 (code absent = « ? », jamais égal).
- P = clair glosé de 259 (lettres des gloses sur les codes < 100, dans l'ordre, normalisées å/ä → a).
- Alignement global Needleman-Wunsch D/P (match +2, mismatch −1, gap −2). **A = lettres identiques alignées / longueur de P.**
- Témoins : 200 clés = permutations des 28 valeurs de KEY-G259 sur les mêmes codes, graine 20261202, même procédure
  (même couverture : les témoins ne profitent pas d'une couverture triviale, et ne la perdent pas non plus).
- **PASS si A ≥ 0,85 ET A ≥ max témoins + 0,30.**
- Indicatif, sans verdict : couverture de KEY-G259 sur tout 260 et hors passage.

## Portée (honnête)
260 est la même lettre que 259 : un PASS ne valide que **la transcription de 260 et l'appariement passage par passage**
(et la cohérence interne des gloses), pas une découverte de clé. Le nouveau, c'est le **clair** de la lettre (absente
d'Arkiv II : antériorité du 13/11 corrigée) et la **clé** des gloses. Un ÉCHEC signalerait une transcription ou un
appariement fautif, ou un second chiffrement (homophones différents).

## Interdits
Aucune seconde exécution ; aucune modification de TRANS-260, GLOSS-259, KEY-G259, du script ou des seuils après la sortie.
Correction éventuelle = ADDENDUM daté.
