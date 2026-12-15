# PROTOCOLE B — lettres « Quem novit » (H2), écrit et gelé AVANT d'ouvrir img 466 en pleine taille (11/11/2026, V3H-B)

Clé gelée : protocole/KEY-H2.txt (construite sur img 443 d. + 465 seulement ; solveur LM puis lecture ; img 466 jamais vue
au-delà de la vignette 1100 px du feuilletage, illisible à cette taille).

RÉSERVE B (fixée par AVENANT-1) : img 466, page GAUCHE, depuis la 1ʳᵉ ligne, lignes entières, jusqu'à franchir 300 lettres
chiffrées (on finit la ligne qui franchit 300) ; si la page gauche ne suffit pas, page droite, même règle.
Transcription signe par signe, mêmes conventions que qn443_v1 (P, S, q, R, x ; clair entre crochets, nombres et signes entre
crochets) dans working/transcr/reserveB_466.txt, gelée par SHA-256 (protocole/RESERVE-B.sha256) AVANT tout décodage.
Signe illisible ou absent de la clé = « ? » (jamais couvert).

MESURE UNIQUE : `python3 -I scripts/mesure_B.py protocole/KEY-H2.txt working/transcr/reserveB_466.txt 3 5 > protocole/MESURE-B.out`
- Décodage mot chiffré par mot chiffré ; normalisation commune (décodage ET lexique) : c,d→d ; u,v,w→u ; i,j,y→i ; ä→a,
  ö→o, ü→u, ß→ss ; les signes à plusieurs valeurs (« d/c ») donnent la classe normalisée « d ».
- Lexique : _shared/cyphersolver/lang/lexicons/de.json.gz (effectif ≥ 5, longueur ≥ 3) ∪ mots de Merian 1655 (lm_de.pkl,
  effectif ≥ 5, longueur ≥ 3) ∪ protocole/GAZETTEER.txt (longueur ≥ 3), normalisés ; un mot chiffré de 2 lettres est couvert
  s'il décode en un mot de 2 lettres de de.json.gz (effectif ≥ 5).
- car = part des lettres décodées couvertes par la segmentation à couverture maximale (par mot chiffré) en mots du lexique
  (mots de longueur 3 à 20) ; « ? » jamais couvert. Accord en mots (mot décodé entier au lexique) rapporté, non décisif.
- Témoins : 200 clés = KEY-H2 dont les valeurs sont permutées entre les signes (graine 1626) ; même normalisation, même car.
- VALIDÉE si car ≥ 0,85 ET car ≥ meilleur témoin + 0,30 ET réserve ≥ 300 lettres chiffrées. Sinon NON VALIDÉE.
- Une seule exécution ; la réserve est ensuite grillée.

CALIBRAGE (fait AVANT le gel, sur les données de construction 443 d. + 465 seulement, transcription v1 brute) :
paramètres (longueur min., effectif min.) = (2,2) : car 0,898 / témoins max 0,707 ; (3,2) : 0,865 / 0,569 ; (3,10) : 0,845 / 0,438 ;
(4,10) : 0,599 / 0,150 ; (3,5) + mots de 2 lettres entiers : 0,869 / 0,497 → retenu (3,5). Aveu : la clé et la métrique ont été
réglées sur les mêmes données ; seule la réserve B (vierge) décide.
