#!/bin/sh
# MESURE UNIQUE E (E1 puis E2) — ne lancer qu'une fois, après gel de PREREG-E2.
D=$WORK/bellievre-matignon-1584
X=$D/sisters
M=targets/matignon1586c3/f276/scripts/measure.py
for P in E1 E2; do
  python3 -I $D/scripts/decode.py $D/key_D.tsv $X/transcription/${P}_portion_final.txt > $X/mesure/${P}_decoded.txt
  (cd $TMP && python3 $M $X/mesure/${P}_decoded.txt 200 > $X/mesure/RESULTAT_${P}.txt 2>&1)
  echo "== $P"; cat $X/mesure/RESULTAT_${P}.txt
done
