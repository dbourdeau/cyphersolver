#!/bin/zsh
# Lancement unique de la mesure K3 (page 34g). Même commande qu'à K2 ; seules les entrées changent.
# Usage : zsh run_K3.sh A|B
cd /Users/bdudout/Documents/cypher/dechiffrements-europe/meyerfeldt-vellingk-1713/mesure-K-34g-3e-mesure || exit 1
X="$1"
python3 -I -B gel/mesure_I.py /private/tmp/claude-501/s/129075132856/scratchpad/meyerfeldt-blind/key-gele/key.tsv ../mesure-K-33d-2e-tentative/clair_K.txt gel/pretraite/K_34g_lecteur${X}.pretraite.txt > RESULTAT-brut-${X}.txt
