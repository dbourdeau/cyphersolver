# NOTES LOT D (transcription visuelle des groupes chiffrés, sans clair)

Fichiers : CHIFFRE-v0155/v0156/v0157/v0520/v0521.txt. Aucun clair lu, aucune table ni clé consultée.
Méthode : recadrages sips (PIL absent), agrandissement x1,4 à x3 sur les passages douteux ; sorties dans le scratchpad, images sources intactes.

## Écarts avec la description du lot
- v0155 : 7 lignes de chiffre (pas 6), 12 groupes en L01-L04, 11 ensuite ; L07 finit contre la reliure.
- v0156 : 16 lignes par page (pas 13/14), page gauche G01-G16, droite D01-D16.
- v0157 : 8 lignes de chiffre, page gauche ; la page droite (clair) n'a pas été lue.
- v0520 : 24 lignes (pas ~27), 12 à 14 groupes par ligne.
- v0521 : chiffre sur la page GAUCHE (la page droite = clair, non lue), 13 lignes (pas ~17).

## Légende des marques (tokens collés au nombre)
- `-` barre ; `+` croix ; `°` anneau (aucun vu) ; `?` doute.
- `"` deux petits traits (″) ; `¨` deux points : formes distinctes, notées séparément. Distinction systématique sur v0520/v0521 ; sur v0155-v0157 elle est faite de visu et moins fiable (traits notés seulement quand ils m'ont frappé : v0155 L01 g5, L04 g2 ; v0156 G01 g6, G04 g3, G08 g8, G14 g11 ; v0157 L02 g1/g6/g9, L05 g9) ; tout le reste `"` y est devenu `¨`. À revérifier si la distinction compte.
- Formes hors liste (écriture de Berlin v0155-v0157), toutes deux nombreuses :
  - `*m` : trait ondulé en forme de « m » (tilde) au-dessus du groupe ;
  - `*t` : trait montant en crochet / « v » (tick), parfois long, au-dessus du dernier chiffre.
  Elles n'apparaissent pas sur v0520/v0521 (Paris), qui n'ont que `"`, `¨`, `+`.
- `_` : tiret long placé entre deux groupes ou en fin de ligne (séparateur ou ponctuation, pas une marque) ; à ne pas confondre avec la barre `-`. Un tiret isolé en marge gauche avant v0520 L03.
- Les marques se posent en haut à droite du groupe, souvent décalées vers le groupe suivant ; l'attribution se fait par la position au-dessus du dernier chiffre.

## Doutes principaux (lecture moins sûre)
- v0155 L04 g8 `195¨` : point au milieu (19·5) ; peut être deux groupes (19 et 5).
- v0156 G02 g5/g7 etc. : l'attribution marque/groupe est sûre à ~90 %. G10 g4 `289` : un point isolé au-dessus du 2, ignoré. D11 g6 `775` : petit trait en fin de 5 ignoré. G14 g11 `135"` : traits ou points ? douteux.
- v0157 L03 g11/g12 : 685 et 352 notés `¨` après zoom.
- v0520 : main ronde, 1/7, 3/5, 6/8 à surveiller. L08 g10-g11 (`179`, `566`), L20 g2 `998` (908 possible), L13 g1 `911+` (croix sur le 1er 1), L22 g1 barbouillé, L05 g7 `378` (pas 376, après zoom), L15 g11 `743+` (pas 740, après zoom), L02/L11 `_`.
- v0521 : L09 g10 `801?` marque en taches ; L11 g10 `43"` (48 exclu après zoom) ; L03 g1 `522"` (5 net, pas 3) ; L06 g7 `512` à cheval sur deux recadrages ; L07 g7 `92"`.
- Le « 0 » en pâté d'encre et les boucles du 9 de v0520/v0521 peuvent se lire 8 : relire sur la vue si un groupe est critique.

## Non fait
Aucun contrôle automatique (pas de PIL/numpy ici) ; recomptage visuel ligne par ligne : v0520 L01 14 groupes, L02 14, L03 12, L04 12, L05 13... à confronter à la longueur attendue si la clé le permet.
