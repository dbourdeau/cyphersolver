#!/bin/sh
# MESURE UNIQUE C — ne lancer qu'une fois, après gel de PREREG-C2.
D=$WORK/matignon-1584-f151
python3 -I $D/scripts/decode.py $D/key_C.tsv $D/transcription/holdout_C_final.txt > $D/mesure_C/holdoutC_decoded.txt
cd $TMP && python3 $D/daniel_tools/targets/matignon1586c3/f276/scripts/measure.py $D/mesure_C/holdoutC_decoded.txt 200 > $D/mesure_C/RESULTAT.txt 2>&1
cat $D/mesure_C/RESULTAT.txt
