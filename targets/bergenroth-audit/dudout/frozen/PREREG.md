# PREREG — pilote de l'audit Bergenroth (CSP Spain I, 1862)

Rédigé le 29/11/2026, AVANT toute lecture du chiffré et avant d'ouvrir les déchiffrements du XIXᵉ siècle
conservés dans les liasses. Haché (SHA-256) dans `GEL.md` avant le lancement des lecteurs.

## Question
Les déchiffrements que Bergenroth déclare avoir faits lui-même (« Deciphered by the editor ») sont-ils fidèles
au chiffré ? On le mesure en confrontant, dépêche par dépêche, une lecture indépendante faite à partir du chiffré
original (AGS, PARES) à trois témoins :
- **W-B** : la copie espagnole « como lo ha descifrado Mr Gustavo Bergenroth », conservée dans la liasse quand elle existe ;
- **W-R** : le déchiffrement fait par un employé de Simancas en 1867, quand il existe ;
- **W-E** : le texte anglais imprimé dans CSP Spain I (BHO, texte double-saisi).

## Dépêches (choisies avant lecture)
| id | PARES | cote | date | CSP I | note de Bergenroth |
|---|---|---|---|---|---|
| D1 | 2207850 | PTR,LEG,52,DOC.127 | Isabelle → Puebla, Laredo, 22/8/1496 | n° 155, pp. 120-121 | « two keys … only one (Roman numbers) extant. Deciphered by the editor » |
| D2 | 2207861 | voir NOTICE | Puebla → Ferdinand et Isabelle, Londres, 15/6/1498 | n° 197, pp. 151-152 | « Cipher. Deciphered by the editor. The rest … deciphered by Almazan » |
| D3 | 2207854 | PTR,LEG,52,DOC.131 | Isabelle → Puebla, 18/8/1496 | n° 153, pp. 114-119 | « two keys … one extant. Deciphered by the editor » |
| (D4) | 2207855 | — | Isabelle → Puebla, 15/9/1496 | pp. 125-128 | réserve, si le temps le permet |
| (D5) | 2207840 | — | F. et I. → Puebla, 10/1/1497 | pp. 131-136 | réserve |

Portion lue : D1 = toutes les lignes chiffrées (img 1-2). D2, D3 = fixées dans `PORTIONS.md` après simple
repérage visuel des images (quelles images sont du chiffré original, lesquelles des déchiffrements), sans rien lire.

## Clés (gelées avant lecture)
- **K1 — code des grands nombres romains** : la clé d'époque AGS PTR,LEG,52,DOC.33 (PARES 2207755, 200 images),
  lue directement par le lecteur. Indépendante de Bergenroth (pièce du XVᵉ s. ; la copie de 1861 de sa main
  n'est utilisée que pour les deux feuillets abîmés, signalés).
- **K2 — alphabet de signes (« Puebla's First Cipher »)** : table de S. Tomokiyo (Cryptiana, Puebla1.jpg,
  SHA dans `GEL.md`), prise comme HYPOTHÈSE. Limite déclarée : Tomokiyo l'a reconstruite à partir de lettres
  pourvues de déchiffrements sur feuilles séparées ; elle peut donc hériter d'erreurs du XIXᵉ siècle. Contrôle :
  toute valeur de K2 non confirmée par au moins deux occurrences lisibles hors de la portion comparée est
  marquée {probable}. Les ajouts/variantes du lecteur sont listés à part.
- Aucune autre source de valeurs.

## Isolement du lecteur (aveugle)
Le lecteur n'a le droit d'ouvrir que : les images de chiffré original listées dans `PORTIONS.md`, les images de
la clé K1, l'image K2. Interdit : les images de déchiffrement des liasses, BHO/CSP, Cryptiana (texte),
cyphersolver (`targets/puebla*`), nos dossiers puebla-1495/1506, tout résumé du contenu. Le brief ne dit rien
du contenu des lettres.

## Produits gelés (avant comparaison)
Par dépêche : `transcription.tsv` (un jeton par ligne : image, ligne, n°, forme vue, type [num|signe|clair|nul],
valeur, statut sûr/{probable}/[restitué]/‹irrésolu›, remarque) ; `lecture.txt` (texte espagnol suivi avec la
même notation) ; `doutes.tsv` (points douteux, options). SHA-256 de ces fichiers dans `GEL.md`.

## Seconde lecture à l'aveugle
Sur chaque point douteux (et au plus 40 par dépêche) : un second lecteur Opus reçoit la vignette et les
options sous forme de FORMES (pas d'interprétation), sans le choix du premier ; il tranche. Accord/désaccord
noté. Les arbitrages sont gelés avec le reste.

## Comparaison (après gel seulement)
Alignement phrase par phrase lecture ↔ W-B, W-R, W-E. Classement de chaque écart :
- **L — faute de lecture** (valeur fausse d'un signe ou d'un nombre, nom confondu) ;
- **O — omission** (passage chiffré absent du témoin) ;
- **A — ajout** (texte du témoin sans appui dans le chiffré) ;
- **C — contresens** (texte bien lu mais rendu par un sens différent ; W-E surtout) ;
- **T — écart de traduction sans perte de sens** (abrégé, paraphrase ; compté, non grave) ;
- **N — notre doute** (écart sur un point que nous lisons {probable} ou ‹irrésolu› : non imputé).
Gravité : 1 = sans effet sur le sens historique ; 2 = détail factuel changé ; 3 = fait, nom ou décision faux.
Imputation : un écart n'est attribué à Bergenroth que s'il porte sur un passage que nous lisons « sûr ».

## Critères (fixés d'avance)
- Pilote « concluant » si les dépêches comparées couvrent ≥ 300 mots lus « sûrs » au total.
- On rapporte : nombre d'écarts par classe et par gravité, pour 100 mots sûrs, et par témoin.
- Pas de seuil de « fiabilité » décrété d'avance : le pilote estime un taux et sa variance pour dimensionner
  la suite. Aucun résultat ne sera présenté comme « nouvelle lecture » (contenu déjà imprimé = EXISTING).

## Écarts au protocole connus d'avance
- Gel seulement local (SHA-256) : l'empreinte n'est pas publiée sur cyphersolver #1023 (accord de Brice requis).
  Les résultats du pilote ne peuvent donc pas servir de mesure « tenue à l'écart » chez Daniel.
- Ce n'est pas une validation de clé contre 200 témoins : K1 est une clé d'époque, K2 une hypothèse publiée.
  Un test bigrammes contre 200 permutations de K2 est fait sur D1 pour vérifier qu'elle produit de l'espagnol.

## Avenant 1 (29/11 ≈ 09:45, AVANT toute comparaison)
- Règle de lecture des ligatures C du code K1 (WAINUT, cyphersolver targets/puebla1496/NOTES.md, à créditer) transmise
  aux trois lecteurs : « ar » = CC ; « ar » + o suscrit = CCC ; « m » surmonté d'un trait = CCCC ; repère 1657 = « o ».
  Règle de paléographie de la clé, sans information sur le contenu des lettres.
- Le gel final et son empreinte (fichier FREEZE) sont transmis au fil ✉️, qui la poste sur cyphersolver #1023 ;
  aucune comparaison avant confirmation de cette publication.
- Catégorie T (traduction/compression du CSP) comptée à part, jamais additionnée à L/O/A/C (demande de Daniel).
