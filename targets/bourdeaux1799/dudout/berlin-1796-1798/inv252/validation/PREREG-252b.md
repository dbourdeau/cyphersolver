# PREREG-252b — NA 2.01.08 inv. 252 : seconde et dernière mesure « même code de Berlin en 1796 ? » (07/12/2026, fil 🔓 Fable)

Accordée par 🔓 Opus après PREREG-252 (lettre N° 34 du 23 avril 1796 : 0,765, écart +0,345, INDÉTERMINÉ selon la barre). Écrit avant toute transcription.
Le N° 34 et le feuillet v0052 droite sont exclus. Quel que soit le résultat, plus aucune mesure sur l'inv. 252 ensuite.

## Pièce (choisie par TAMIS-Fable sur miniatures, en-têtes seuls regardés)
Lettre de Bourdeaux, Berlin, 15 octobre 1796 (N° 76 ou 78). Original chiffré : v0193 droite, v0194 gauche, v0194 droite, v0195 gauche (fin des groupes puis
clair). Copie au net : v0195 droite et v0196 gauche. Si les agents constatent que la pièce commence ou finit ailleurs dans v0192–v0197, ils transcrivent la
pièce réelle et le disent ; si original et copie ne portent pas le même N° et la même date : « appariement faux », pas de mesure.
Exposition déclarée : je n'ai vu aucune de ces vues. Rien n'a été décodé. La table n'a pas changé depuis PREREG-252.

## Méthode (identique à PREREG-252)
Chiffre : un agent à l'aveugle, CONSIGNE-PASSE-BERLIN, sans table ni clair (crop252b.py, phase « chiffre »). Clair : un autre agent, CONSIGNE-CLAIR-BERLIN
(phase « clair »). Gel des deux fichiers (sha + RFC 3161) avant la mesure. Toute pièce étrangère transcrite en annexe est écartée avant décodage et déclarée.
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H.tsv transcriptions/L252b-chiffre.txt clairs/L252b-clair.txt 1796 200
Table TABLE-BERLIN-H.tsv (sha c6d91053…71d8), script mesure_berlin.py (sha 7b1943e1…cb48), inchangés.

## Critères (fixés ici, inchangés)
MÊME CODE : score ≥ 0,85 ET écart au meilleur des 200 témoins ≥ +0,30 ET ≥ 40 mots décodés.
CODE DIFFÉRENT (ou appariement faux, ou transcription inutilisable) : écart < +0,10.
Sinon INDÉTERMINÉ ; < 40 mots décodés = INDÉTERMINÉ. Une seule exécution, rien n'est retouché après.
Conclusion sur l'inv. 252 : « même code en 1796 » n'est acquis que si CETTE lettre atteint MÊME CODE ; sinon le statut reste indéterminé pour les deux lettres.
