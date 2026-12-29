# Résultats du lecteur A — câbles 17481, 17538, 17539, 17556 (29/12/2026)

Critère : `CRITERE.md`, haché avant tout comptage (`CRITERE.sha256`). Transcriptions et décodages gelés avant ouverture des copies en clair (`GEL.sha256`) ; aucune lettre n'a été changée ensuite.

## Les deux décomptes côte à côte

| Câble (décalage) | Mots chiffrés | Strict publié (Bourdeau) | Strict, lettres de A | dont sans aucune lettre douteuse | Strict chez les deux lecteurs | Avec copie du même message | Mots absents de la copie | Mots où A et Bourdeau divergent |
|---|---|---|---|---|---|---|---|---|
| 17481 (8) | 23 | 20/23 | 22/23 | 19 | 19 | 23/23 | 0 | 4 |
| 17538 (17) | 106 | 77/106 | 97/106 | 92 | 73 | 106/106 | 0 | 32 |
| 17539 (9) | 113 | 57/115 | 95/113 | 79 | 56 | 113/113 | 0 | 54 |
| 17556 (4) | 24 | 17/25 | 21/24 | 16 | 16 | 24/24 | 1 | 7 |

- « Avec copie » = mots stricts + mots non stricts donnés par la copie du même message, à la même place. Avec les lettres publiées, ce décompte est le même pour 17481, 17538 et 17539 ; pour 17556 il serait de 23/24, car RECIBIDO chiffré n'est strict que dans ma lecture et n'a pas de correspondant propre dans la copie.
- Aucun passage APARTE ni mot de code privé dans ces quatre câbles.
- Le détail mot par mot est dans `mots_<câble>.tsv`, les lettres divergentes dans `differences_<câble>.tsv`.

## Réserve principale : mon décompte strict est optimiste

Ma lecture des lettres n'est pas aveugle au sens. Je connaissais le décalage et la langue, et le passage de `NOTES.md` lu pour le décalage résumait aussi le sujet de 17538 et 17539. Sur ces captures, M/N/W/H, E/K/Z, F/R/P et C/G/O sont souvent impossibles à séparer par la seule forme ; là où la forme hésitait, le mot espagnol a pu peser. Les mots contenant une telle lettre sont marqués dans `mots_*.tsv`, mais des hésitations non marquées restent probables.

Mon décompte strict ne doit donc pas remplacer le décompte publié sans une lecture à l'aveugle sur les images d'origine. La colonne « strict chez les deux lecteurs » est la base la plus prudente. Sur les lettres divergentes, la copie s'accorde plus souvent avec A (3/4, 42/50, 83/98, 8/10), mais ce n'est pas une preuve d'une meilleure lecture, pour la même raison.

## Même message ?

- **17481 / copie 17480** : oui. Mêmes mots, même date, même signature. La copie n'est pas plus courte ; seul SALUDOLO (en clair) et l'indicateur JIOVX n'y sont pas. Destinataires : « Secretario Hacienda, care Consulmex » contre « Luis Montes de Oca, Secretario Hacienda » ; c'est la même personne.
- **17538 / copie 17537** : oui, aucun écart de mot dans le corps.
- **17539 / copie 17540** : oui. La copie porte « (el) presidente (de la) republica » ; EL et DE LA, entourés à la main, ne sont pas dans le chiffré.
- **17556 / image 2** : oui. Écarts dans les mots en clair seulement (302 / trescientos dos, creyera / creyere, stop final).

## Totaux différents des totaux publiés

- **17539 : 113 et non 115.** Le décompte publié compte DE et LA après « presidente », absents du chiffré.
- **17556 : 24 et non 25.** Le décompte publié compte un « stop » final ; je lis là quatre lettres de remplissage (EBBBB : A + XXXX, le A finissant ESA). Son « mot non lu » est RECIBIDO : il est chiffré, puis répété en clair ; la copie ne le porte qu'une fois. C'est mon seul mot sans correspondant propre dans la copie, et il est lu par la clé (4e lettre douteuse, S ou F).

## Ce qui change, câble par câble

- **17481** : strict 22/23 au lieu de 20/23 (OTROS, YA, ORDENALE obtenus ; USANDO perdu, car j'ai lu M là où la copie et Bourdeau donnent W) ; 23/23 avec la copie.
- **17538** : strict 97/106 au lieu de 77/106 ; 106/106 avec la copie. Non stricts chez moi : programa (1re occurrence), constitucionales, septiembre, ejecutivo, decidido, presido, capitales, estimamos, definitivas.
- **17539** : strict 95/113 au lieu de 57/115 ; 113/113 avec la copie. Non stricts chez moi : presidente, personalmente, tratada, que, convenciones, expone, expusiera, antecedentes, caso, y (deux fois), deslizado, quince, aceptado, sino, convencion (dernière), cuyo, bajo.
- **17556** : strict 21/24 au lieu de 17/25 ; 24/24 avec la copie. Non stricts chez moi : borja (deux fois) et cualquier.

## Erreurs qui semblent être du chiffreur

Les deux lecteurs transcrivent la même lettre fautive ou la même omission : EPQYM (Q pour U, cualquier) en 17556 ; VAVTL ZMFGI (T omis, ejecutivo) et septiembre sans E final en 17538 ; KREVJ (E pour C, capitales) en 17538 ; AJTJM (T pour C, tratada), NFYXW (F pour G, expone), presidente sans son deuxième N et une N omise dans convenciones en 17539. Si l'image d'origine confirme ces lettres, ces mots ne peuvent pas devenir stricts. KREVJ et NFYXW restent douteux chez moi.

## Ce que je n'ai pas pu lire

- 17538 : trois lettres de UV___ (definitivas), encre pâle.
- 17539 : 13 lettres laissées « _ », dont une masquée par le curseur de la souris dans la capture (WCXB_, le Q de « que ») ; à revoir sur l'image d'origine.
- 17481 et 17556 : tout est transcrit, avec doutes marqués.

## Écarts au protocole

- Après ouverture des copies, j'ai changé le **découpage** (aucune lettre) en cinq endroits : USAN DE → USANDO, BORDA → BORJA (deux fois), DARA USTED → DAR A USTED, ESPECIAL [_] DE CARBAJAL E ROSAS → ESPECIAL Y DE CARBAJAL Y ROSAS. Décompte strict avant cette étape : 24/24, 97/106, 95/111, 23/24. J'avais donc pris comme stricts des mots espagnols plausibles mais faux, ce qui montre le biais décrit plus haut.
- EXPONGANLE, écrit d'un tenant dans la copie, est compté pour deux mots, comme dans le décompte publié.
- Lecture faite sur des captures d'écran 1:1, pas sur les fichiers d'origine.
