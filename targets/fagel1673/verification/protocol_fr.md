# Protocole - Fagel a Amerongen, avril 1673 (NL-HaNA 1.01.02 inv. 8564)
Ecrit le 2026-12-23 17:28:39 +0100, avant toute transcription et tout calcul.

## Deja connu au moment d'ecrire (a declarer)
- Images vues en reduit (1400 px) : v. 225-227 et 809-814. Aucun score calcule.
- Deux dechiffrements d'epoque reperes dans le volume : v. 811 droite = clair des passages chiffres de la lettre (v. 809 droite - 810) ;
  v. 814 droite = clair des passages chiffres de la resolution de Hollande du 29 mars 1673 (v. 812 droite - 814 gauche).
  La v. 225 gauche (brouillon, mots soulignes) = clair de la v. 226 droite (octobre 1672, autre chiffre).
- Hypotheses formees a l'oeil, sur les deux pieces : 33, 37, 38, 39, 43 en tete de mot = changement d'alphabet ; dans l'alphabet « 39 »,
  suite descendante (a=31, e=27, n=19, t=13). La piece de test n'est donc pas vierge pour moi : vue en reduit, quelques mots essayes de tete.
- v. 226 : regle publiee de targets/crommon1672 (capitale = 25, tour de 24 lettres, trois suites 25-48, 49-72, 73-96) ; un seul mot verifie a la main (H.55.79.47 = hoof).

## Piece 1 : chiffre de 1673
- Chiffre : deux copies par deux agents separes, sans cle, sans clair, sans l'autre copie. Clair : deux copies par deux autres agents qui ne voient pas le chiffre.
- Apprentissage : la LETTRE seule (v. 809D-810) et son clair v. 811D. Cle gelee (SHA-256) avant toute comparaison de la RESOLUTION avec son clair v. 814D.
- Cle : pour chaque indicateur, table nombre -> lettre. Si les valeurs attestees d'un alphabet suivent une suite reguliere (pas constant), les cases
  absentes sont remplies par la regle, marquees « regle ». Un indicateur absent de la lettre reste sans valeur, sauf regle generale ecrite dans la cle gelee.
- Test (une fois) : resolution, mots chiffres de 3 lettres ou plus rendus par la cle gelee, retrouves lettre pour lettre dans l'ordre dans le clair v. 814D
  (u=v, i=j=y, c=k ; alignement par plus longue sous-suite commune de mots).
- Temoins : 200 cles, lettres melangees a l'interieur de chaque alphabet, graine 20261223 ; second tirage graine 1673.
- Reussite : part des mots >= 0,60 ET superieure au maximum des 400 temoins + 0,30. Partiel : >= 0,30 et au-dessus du maximum. Sinon echec, dit en tete.
- Les codes (nombres de trois chiffres) ne comptent pas dans le test ; leurs valeurs viennent du clair et sont marquees ainsi.

## Piece 2 : v. 226 (octobre 1672)
- Meme regle de copie. Cle publiee de crommon1672 appliquee SANS changement. Test : mots chiffres (hors codes) retrouves dans la v. 225 gauche ;
  temoins : 400 alphabets melanges sous la meme regle (memes graines), memes seuils.

## Compte strict
En mots chiffres ; un mot au nombre douteux, fautif ou devine = trou. Texte connu en clair a l'epoque : aucune solution revendiquee, credit « transcription » et cle.
