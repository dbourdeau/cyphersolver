# PREREG-252 — NA 2.01.08 inv. 252 (légation de Berlin, 1796) : même code que la table de Berlin 1799-1800 ? (07/12/2026, fil 🔓 Fable)

Question de TAMIS-Fable, une seule mesure, calquée sur PREREG-253 (inv. 253 : MÊME CODE, 0,92). Écrit avant toute transcription.

## Pièce
Lettre « Berlyn 26 April 1796 », d'après le repérage de TAMIS-Fable sur miniatures (non vérifié par moi) :
chiffre v0053 page droite + v0054 page gauche ; copie en clair v0054 page droite + v0055 page gauche.
Si les agents constatent sur le HD que le chiffre ou la copie commence ou finit ailleurs (dans v0052–v0056), ils transcrivent la pièce
réelle et le disent ; si la copie n'est pas celle de ce chiffre (autre N°, autre date), le test est déclaré « appariement faux » sans mesure.
Exposition déclarée : je n'ai vu aucune de ces vues, ni en miniature ni en HD. Rien n'a été décodé.

## Méthode
Chiffre : un agent, à l'aveugle, CONSIGNE-PASSE-BERLIN, sans table ni clair (script crop252.py, phase « chiffre », qui refuse les pages de copie).
Clair : un autre agent, CONSIGNE-CLAIR-BERLIN (phase « clair »). Les deux fichiers sont gelés (sha + RFC 3161) avant la mesure.
Table : TABLE-BERLIN-H.tsv d'Opus (sha c6d91053…71d8), script mesure_berlin.py (sha 7b1943e1…cb48), copies inchangées.
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H.tsv transcriptions/L252-chiffre.txt clairs/L252-clair.txt 1796 200

## Critères (fixés ici, identiques à PREREG-253)
MÊME CODE : score ≥ 0,85 ET écart au meilleur des 200 témoins ≥ +0,30 ET ≥ 40 mots décodés.
CODE DIFFÉRENT (ou appariement faux, ou transcription inutilisable) : écart < +0,10.
Sinon INDÉTERMINÉ ; < 40 mots décodés = INDÉTERMINÉ. Une seule exécution, rien n'est retouché après.
Un score entre 0,70 et 0,85 avec écart ≥ +0,30 sera rapporté « INDÉTERMINÉ selon la barre, même code très probable », sans changer le verdict formel.
