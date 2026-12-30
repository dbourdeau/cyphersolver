# kauderbach1754, contrôle des quatre lettres sur image : règle et liste (écrites avant d'ouvrir les images)
30/12/2026. Comptes de origin/main reproduits avec v10_relabel.measure_text : R1959 131/138, R1044 210/223,
R2082 135/146, R1958 178/193, dossier 2638/2969. Barre 95 % : R1959 132/138, R1044 212/223, R2082 139/146, R1958 184/193.
Non fait en aveugle : l'opérateur connaît la transcription, la clé et la lecture avant de voir l'image.

## Règle
1. La clé de 1754-58 (key.json) est REFAITE ici ; DECODE R936 est la clé de 1761, autres nombres (NOTES le dit).
   La règle README du 14/11/2026 (faute d'un chiffre du scribe) NE S'APPLIQUE PAS : une faute vue sur l'image reste un trou.
2. Issue (a) : l'image porte clairement d'autres chiffres que la transcription et la clé, inchangée, donne alors le mot entier : lu.
   Chiffre qui peut se lire de deux façons : décrit, compté trou dans le compte prudent, candidat à la relecture aveugle.
3. Issue (a') : sans changer un chiffre, la clé donne telle quelle un mot français d'époque que la lecture avait remplacé : lu
   (même règle que la ronde du 20/12, « reader emendations reverted »). Un chiffre isolé (déjà traité « stray » par decode.py) peut
   être replacé dans la coupe des paires, sans changer de chiffre, comme en R1954 ; compté à part.
4. Issue (c) : tout le reste, y compris mot deviné par le sens, groupe absent (sur[r]tout), groupe en trop dans un mot.
5. Une nouvelle valeur de clé (ex. 39) n'est pas adoptée ici ; signalée seulement.
6. Un sigle en clair ([P.], [G.]) compté trou par le seul effet du script (2 caractères) : signalé à part, jamais nécessaire au seuil.
7. Les mots comptés lus mais où la clé donne un groupe de trop ou autre sont contrôlés aussi ; s'ils tombent, le compte baisse et on le dit.
8. Compte : v10_relabel.measure_text, puis « clé seule » à côté.

## Trous (groupes numérotés g dans cipher/R*.txt)
R1959 : [P.] (sigle, avant g022) ; surtout g166-169 (24 63 29 91 29) ; intrigue g235-241 (07 27 29 92 14 62 31) ;
 plusieurs, fois g271-281 (11 69 63 36 16 63 92 44 {7} 01 24) ; ai g319-321 (63 14 {2} 03) ; ministre g354-358 (32 39 19 11 19).
R1044 : [d]'aujourd'hui g062-071 (33 04 14 91 92 64 61 63 14) ; membres g088-093 (94 16 94 31 13 24) ; fait g178-181 (02 47 43 29) ;
 grand g217-221 (72 19 32 64) ; [G.] sigle avant g252 ; 3 trous + "accredite" g289-300 (64 14 71 19 11 16 94 47 26 31 06 64) ;
 aigres g312-320 (29 03 24 63 {1} 11 63 16 24 46) ; derniere g424-433 (41 02 92 32 06 72 63) ; sur g456-459 (24 24 92 07) ;
 fin g613-628 (11 92 73 11 03 19 14 36 11 63 03 29 41 99 64 31 03 03).
R2082 : pour […] [?] g050-058 (12 32 64 12 92 11 63 03 92 46) ; qui g136-141 (21 63 97 66 66 07) ; pr[…] g202-205 (07 39 / 64) ;
 certains […] g294-302 (24 21 29 12 32 97 26 41) ; pitoyable g324-331 (41 11 14 29 61 19 31 07) ; avoir g339-348 (11 03 24 04 {0} 19 02 26 16 19) ;
 assemblée g418-425 (19 24 24 94 31 07 16 02).
R1958 : colonel g052-057 (96 69 73 09 09 13) ; assuré g069-072 (19 24 24 03) ; sa g073-076 (62 24 96 63) ;
 grande g137-145 (69 63 24 {7} 29 21 92 19 32 02) ; s'affectionnat, + "à" g153-164 (21 09 49 47 16 43 29 14 44 19 21 29 71) ;
 meme g216-221 (62 69 63 14 16 94 16) ; elles g307-312 (96 94 16 {1} 36 69 07 24) ; desesperoit g325-333 (93 09 02 24 11 16 92 01 29) ;
 […] g356-361 (29 14 74 26 62 06) ; on g475-482 (29 33 91 13 16 79) ; trouvé qu'on y g520-534 (62 14 12 37 29 03 63 63 62 22 13 {9} 16 79 29).
 Déjà vu dans le texte avant l'image : la clé donne "ne perfectiona cette affaire", "j'ai entreuu que", et aucun groupe entre "ici" et "et que".
Mots comptés lus, à contrôler : R1959 m'a sondé g265-271 (94 19 63 63 24 44 02 92), n'etois g332-337 (32 97 26 01 24) ;
 R1044 craint g153-156 (43 92 12 27 29), avoit g371-376 (44 04 41 01 29), continent g583-590, a eté dit g363-370 ;
 R2082 allumer g165-174, humilier g316-322 ; R1958 impatiences g239-246, sentoit g242-248, anticontinentistes g265-277.

## Témoins (36 groupes sûrs par lettre, fixés ici)
R1959 g034-045, g175-186, g312-323 ; R1044 g025-036, g216-227, g473-484 ; R2082 g018-029, g167-178, g266-277 ;
R1958 g075-086, g204-215, g458-469. Accord = groupes dont les deux chiffres se lisent sur l'image comme dans cipher/.
