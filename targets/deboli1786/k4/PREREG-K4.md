# PREREG K4 - table 3865 (Deboli), pieces de 1783 (AGAD, Zbior Popielow, sygn. 9)
Ecrit le 23/12/2026 18:47 CET, agent Claude Opus 5.6, AVANT toute transcription des pieces ci-dessous et avant toute ouverture d'un clair de Z2-183.
Vu avant d'ecrire : vignettes d'ensemble de ZbPop 9 (reperage des dates), aucune lecture. AKP 265 (clairs du Cabinet de 1783) : NON ouvert, reserve a un controle ulterieur par un tiers.

## Cle
K4 (key/K4.tsv, key/K4.pkl) : 19 paires chiffre/clair deja consommees (les 16 de K3 + Z2-023, Z2-119, Z2-146), 19 435 groupes, 1 832 entrees.
Methode : tools/k4lib.py (alignement avec frontieres de mots, loi de valeurs par groupe, ordre alphabetique ; decodage par faisceau avec modele de langue).
Reglages fixes : wl = 0,15, bon = 2,2, choisis par validation croisee (une piece hors) sur Z2-146, Z3-10, Z2-208, Z3-25, Z3-03 :
S = 0,760 / 0,685 / 0,691 / 0,709 / 0,728. K3 aux memes conditions : 0,645 (Z2-146) ; 0,657 (Z2-208) ; 0,662 (Z3-25) ; 0,658 (Z3-03).
Ces scores sont legerement optimistes (reglage de deux parametres sur les memes pieces).

## Test A (exactitude, avec clair) : Z2-183, 10 ou 16/11/1786, AGAD ZbPop 2 img 183 d. et suite
- Portion : 183 d. entiere, prolongee page a page jusqu'a au moins 200 groupes ; arret avant un groupe 2345 ou 9933. Piece jamais transcrite ni mesuree (secours non utilise de R4).
- Ordre : chiffre transcrit et hache -> decodage K4 hache -> clair AKP 269 img 325-326 ouvert, transcrit, hache -> UNE mesure.
- Si la date ou le texte ne correspondent pas (S de la cle vraie < 0,20) : test vide, dit comme tel, pas de piece de remplacement.
- Mesure : measure_r3.py inchangee (mots du clair recouverts exactement), une valeur par occurrence issue du decodeur.
- Temoins : 200 cles aux valeurs permutees entre groupes (graine 20261223*1000+i), memes decodeur, lexique et modele de langue.
- VALIDEE : S >= 0,85 et marge >= 0,30 ; PARTIELLE : marge >= 0,30 ; sinon ECHEC. Pronostic : PARTIELLE, S entre 0,68 et 0,76.

## Test B (1783, sans clair) : trois pieces tenues a l'ecart
- B1 = 12/8/1783, img 203 d.-204 g. ; B2 = 19/8/1783, img 209 d.-210 g. ; B3 = 10/10/1783, img 240 d.-241 g. ; arret avant un groupe 2345.
- Statistique : log-vraisemblance moyenne par lettre du texte decode (modele de langue du decodeur, fixe), cle vraie contre les 200 memes permutations.
- REUSSI pour une piece si la cle vraie depasse le meilleur des 200 temoins ; annonce pour chaque piece, sans selection.
- Ce test dit que la cle donne du francais suivi sur 1783 ; il ne mesure PAS l'exactitude mot a mot. Le decodage hache peut etre mesure plus tard contre AKP 265.

## Ensuite
Lecture par le sens : surs / probables / non lus, compte par groupes ; jamais « lu » sans seconde lecture aveugle. Le contenu est a classer « existing » (clair d'epoque en AKP 265).
Aucune modification de K4 apres cette ligne ; toute valeur nouvelle va dans un fichier a part.
