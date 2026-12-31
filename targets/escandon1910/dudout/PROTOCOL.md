# Protocole udlap-escandon (écrit et haché avant l'ouverture de toute image et avant toute transcription)

Déjà connu, par le brief : les 10 premiers groupes de 3729 (43 72 48 70 73 50 93 72 24 79), les 15 premiers de 2284 et « agradeceré á Ud. »,
le fait que 3729 porte des lettres au crayon et que la notice de chaque folio donne un clair. Je n'ai ouvert aucune image ni lu aucun clair.
Des tables publiées de 1910 (Andrew Beling) ont été affichées : elles vont jusqu'à 99, la clé de 1896 s'arrête à 62.

1. Copie. Pour chaque folio, deux copistes (agents séparés, contexte neuf) copient nombres et mots en clair, puis pour 3729 les lettres au crayon.
   Ils ne reçoivent ni clé, ni clair, ni les groupes du brief. Un arbitre tout aussi aveugle tranche les désaccords sur l'image.
   Les gloses de 3729 sont visibles pendant la copie : elle n'est pas aveugle aux lettres. Aucun groupe n'est corrigé d'après le sens.
   Un groupe douteux finit par « ? » et compte avec sa meilleure lecture ; illisible = « ?? », il compte dans le total, sans valeur.
2. Clair : copié de la notice sans correction, par un agent qui ne copie pas les groupes. Copies, arbitrages et clairs sont hachés avant toute mesure.
3. Portion réservée : 2e moitié des groupes de 2284 (après le groupe ceil(n/2)).
4. Piste A (principale) : table construite par construire.py avec tout 3729 (crayon et clair) et la 1re moitié de 2284 (clair), puis mesurée une
   fois sur la portion réservée.
   Piste B : parmi toutes les tables key.tsv de main ayant au moins 20 valeurs, choisir.py prend celle qui a le meilleur accord strict hors
   portion réservée ; cette seule table, telle quelle, est mesurée une fois sur la portion réservée.
5. S = groupes en accord avec le clair / groupes réservés ayant une valeur dans la table. ATTEINT si S >= 0,85 ET S >= meilleur témoin + 0,30,
   avec au moins 30 groupes à valeur (sinon : non concluant). Témoins : 200 tables, mêmes nombres, valeurs mélangées, graine 22843729.
   Donné à côté : accord strict sur tous les groupes, et la feuille entière (secondaire, non décisif, en partie circulaire pour A).
6. Repli, fixé d'avance : si les copistes de 2284 s'accordent sur moins de 85 % des groupes, si plus de 25 % sont « ?? », ou si le clair de 2284
   manque, 2284 n'est pas mesuré. On construit alors sur la 1re moitié de 3729 et on mesure sur sa 2e moitié, mêmes seuils.
   Si le clair des deux manque, les gloses servent de clair pour 3729 et c'est dit.
7. Après la mesure, sans changer le verdict : liste nombre -> lettre des deux paires entières, comparée à la table B et à la clé de 1896 :
   confirmée, nouvelle, contradictoire, avec le nombre d'occurrences. Une valeur vue une seule fois est dite telle. Aucun trou rempli par
   formule ou par rangée.
8. Tout résultat est publié tel quel. Ce sont des paires chiffré/clair : aucune lecture nouvelle. Lectures de modèles Claude, sans relecture humaine.
