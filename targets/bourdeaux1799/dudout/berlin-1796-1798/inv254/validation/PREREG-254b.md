# PREREG-254b — remplace PREREG-254 (annulé sans mesure), 07/12/2026, fil 🔓 Fable

## Pourquoi PREREG-254 est annulé
Sa clause : « si la copie en clair de v0037 droite n'est pas celle de cette lettre, le test est annulé sans mesure ».
Constat sur image : v0037 droite est la fin EN CLAIR de l'original (nouvelles de cour, « Heil en respect / Bourdeaux »
autographe), pas une copie déchiffrée. Aucune mesure n'a été lancée, rien n'a été décodé, la table n'a pas été ouverte.

## Ce que montre le volume (vues à 1000 px, regardées APRÈS le gel du chiffre, 15:45:40 GMT)
Les originaux sont de petits bifeuillets posés sur les copies. Les 23 lignes transcrites (v0036 droite + v0037 gauche)
sont suivies en clair de « Den heer Erf Prins van Oranje … » ; la copie « N° 3, Berlyn 16 Jan. 98 » (v0034 droite,
v0035 gauche et droite) finit par « De Heer Erfprins &c. (get.) Bourdeaux ». Hypothèse fixée ici : ces 23 lignes sont
la FIN du chiffre de la lettre N° 3 du 16 janvier 1798 (début du chiffre : v0033 droite, 6 lignes, et v0034 gauche,
13 lignes, non transcrites), et leur clair est dans la copie N° 3. (L'en-tête « N° 4 / 20 Jan. » visible sous la
feuille en v0036 est celui de la copie suivante.)
Exposition déclarée : j'ai vu les pages de la copie N° 3 à 1000 px (quelques mots lisibles : « Ministerie »,
« neutraliteits armee », « Hertog van Brunswyk ») après le gel du chiffre ; la table n'a jamais été ouverte.

## Test
- Chiffre : transcriptions/L254-0036-chiffre.txt, déjà gelé (GEL-254-chiffre.sha256, DigiCert 15:45:40 GMT), inchangé.
- Clair : copie N° 3 entière, de « Hoe zeer het Ministerie » à la dernière ligne avant « De Heer Erfprins &c. »,
  transcrite maintenant sur images pleine résolution, sans table ; fichier clairs/L254-N03-clair.txt, gelé + RFC 3161.
  Le clair couvre toute la lettre alors que le chiffre n'en est que la fin : le score (LCS des mots décodés dans le
  clair / mots décodés) le tolère ; les témoins subissent la même condition.
- Table, script, graine, témoins, commande et critères : ceux de PREREG-254, mot pour mot, avec le fichier clair
  ci-dessus :
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H.tsv transcriptions/L254-0036-chiffre.txt clairs/L254-N03-clair.txt 1798 200
- MÊME CODE : score ≥ 0,85 ET écart ≥ +0,30 ET ≥ 40 mots décodés. CODE DIFFÉRENT (ou hypothèse d'appariement
  fausse, ou transcription inutilisable) : écart < +0,10. Sinon INDÉTERMINÉ. Une seule exécution.
