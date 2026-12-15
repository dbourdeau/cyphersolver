# PREREG-F2 — 7103 feuille 2 (UNAM 3240, « pv sheet 2 », Werther → Wagner, 24/5/1911), 14/12/2026
Gelé AVANT tout décodage de la feuille 2 par une clé quelconque. Portion NEUVE : la feuille 2 n'a jamais été vue avant ce jour
(ni par la sélection de clé de PREREG-0912, ni par la planche MD1-1112).
Transcription : 2 passes aveugles indépendantes (Opus) + arbitrage sur la forme (transcriptions/1412-f2/ARBITRAGE.md) ; segments chiffrés
= mots classés X par les deux transcripteurs ; « ordele » et « esten » (disputés) hors mesure. Fichier mesuré : gel/T-F2-chiffre.txt
(10 segments, n = 304 lettres).
Règle unique : clé cle/v22_dominguez.tab.json TELLE QUELLE (sha256 79b3c132…d13f), ordre RC, décodage par paires dans chaque segment
(segments = suites de groupes chiffrés entre deux mots clairs, concaténés, comme pour la feuille 1 en 0912). Aucune réparation, aucun
décalage, aucune variante.
Statistique, témoins et seuil : ceux de PREREG-0912 (protocole/0912/PREREG-0912.md, mesure NON VALIDÉE le 09/12 : agrégat 0,516),
repris sans changement : scripts/measure_0912.py (car de measure2.py ; lexique dormer-1679-1697/c02-2026-11-05/lex/es.json.gz,
sha256 0c49f0d4…68df) ; 200 clés témoins appariées = permutations des valeurs de v22 sur les mêmes paires (graine 1462).
PASS : car(H) >= 0,85 ET car(H) >= max des 200 témoins + 0,30 ET n >= 300. Mesure unique ; sortie brute dans MESURE-F2.txt.
Commande : python3 gel/measure_0912.py <es.json.gz> gel/ gel/SELECTION-F2.tsv gel/T-F2-chiffre.txt
Biais déclarés : (1) v22 est une fiche du fonds González Garza, choisie pour 7103 par la structure (SELECTION-0912), pas une clé prouvée
pour ce trafic ; la feuille 1 décodée avec elle donne un texte cohérent (vue avant ce gel). (2) L'arbitre connaît la clé ; une seule
divergence tranchée, sur l'espacement. (3) Le segment « tshapoqdco » contient « ha », paire impossible dans v22 (a n'est pas une colonne) :
vu à la transcription, laissé tel quel. (4) Les mots clairs de la feuille 2 (garantías, pacificación…) ont été vus.
