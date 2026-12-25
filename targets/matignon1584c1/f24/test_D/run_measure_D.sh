#!/bin/sh
# MESURE UNIQUE D — ne lancer qu'une fois, après gel de PREREG-D2.
D=$WORK/bellievre-matignon-1584
python3 -I $D/scripts/decode.py $D/key_D.tsv $D/transcription/f24_portion_final.txt > $D/mesure/f24D_decoded.txt
cd $TMP && python3 targets/matignon1586c3/f276/scripts/measure.py $D/mesure/f24D_decoded.txt 200 > $D/mesure/RESULTAT.txt 2>&1
cat $D/mesure/RESULTAT.txt
