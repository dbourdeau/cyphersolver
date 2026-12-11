# PREREG-254c — extension de la table de Berlin par les paires chiffre/clair de l'inv. 254 (07/12/2026, fil 🔓 Fable)

Demandé par 🔓 Opus après PREREG-254b (même code, 0,8861). Écrit AVANT toute extraction de valeur.

## Lettre tenue à l'écart (une seule)
**N° 76, Berlyn, 4 septembre 1798** (« Geheim ») : chiffre v0309 droite (sous l'en-tête) + v0310 gauche ;
copie en clair du commis v0310 droite + v0311 gauche, jusqu'à « (get.) Bourdeaux » exclu.
Choisie loin dans le volume (vue 309 sur 591, dernier groupe de chiffrés), sur vues à 1000 px, sans décodage.
Exposition déclarée : j'ai vu ces deux vues à 1000 px (début de la copie lisible : « Het Ministerie heeft de Nota
des Burgers Sieyes … ») ; aucun groupe n'a été décodé, la table n'a pas été appliquée.
Elle ne sert ni à l'alignement ni à l'extraction. Elle n'est transcrite qu'APRÈS le gel de la table étendue.
La portion v0036 droite + v0037 gauche (N° 3, déjà mesurée) est exclue de tout : entraînement et test.

## Entraînement
Toutes les autres paires chiffre/clair du volume repérées par TAMIS (v0004–v0013, v0029–v0042 sauf v0036 d./v0037 g.,
v0292–v0308, v0312–v0313), autant qu'il s'en transcrit. Chiffre selon CONSIGNE-PASSE-BERLIN, clair selon
CONSIGNE-CLAIR-BERLIN (copies des consignes d'Opus), une passe par des agents sans accès à la table.
Alignement : copie inchangée de scripts/aligne_auto.py d'Opus, itéré (table de base + valeurs déjà retenues),
puis revue ; aucun alignement fait à la main sans trace.

## Règle de retenue (fixée par Opus)
Une valeur entre dans key_additions_254.tsv seulement si elle est vue ≥ 2 fois, dans ≥ 2 lettres différentes de
l'inv. 254, en alignement sans ambiguïté (ancres des deux côtés, appariement 1:1), sans valeur concurrente majoritaire.
Les valeurs vues une seule fois vont en colonne « hapax », hors table. La table de base (TABLE-BERLIN-H.tsv,
sha c6d91053…71d8) n'est pas modifiée ; un code déjà présent dans la table de base n'est jamais remplacé.

## Mesure (une seule exécution)
Table mesurée : TABLE-BERLIN-H-plus254.tsv = table de base + additions retenues, gelée (sha + RFC 3161) AVANT
l'ouverture de la lettre tenue à l'écart en pleine résolution.
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H-plus254.tsv transcriptions/L254-N76-chiffre.txt clairs/L254-N76-clair.txt 1798 200
  /usr/bin/python3 -I validation/couverture.py validation/TABLE-BERLIN-H.tsv      transcriptions/L254-N76-chiffre.txt
  /usr/bin/python3 -I validation/couverture.py validation/TABLE-BERLIN-H-plus254.tsv transcriptions/L254-N76-chiffre.txt
Script mesure_berlin.py : sha 7b1943e1…cb48, inchangé. couverture.py : compte les groupes ayant une valeur.

## Critères (les trois ensemble = EXTENSION VALIDÉE)
1. score ≥ 0,85 ;
2. écart au meilleur des 200 témoins ≥ +0,30 ;
3. couverture (groupes ayant une valeur) avec la table étendue ≥ couverture avec la table de base **+ 5 points**
   (ex. 0,38 → ≥ 0,43), ET ≥ 40 mots décodés.
Si 1 et 2 tiennent mais pas 3 : « extension sans gain net », les additions ne sont pas proposées à la fusion.
Si 1 ou 2 manque : « extension NON validée » ; pas de seconde mesure, pas de retouche des additions après coup.
Référence connue avant ce test : couverture de la table de base sur la portion N° 3 = 100/265 = 0,377.
