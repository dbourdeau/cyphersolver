#!/bin/sh
# leave-one-out: rebuild key without doc X, score X with mesure_fr
M="$(dirname "$0")/../../../../targets/bourdeaux1808/dudout/inv319-fr/scripts/mesure_fr.py"
ALL="57:fr57 94:fr94 65a:fr65_1806 81a:fr81_1806 65b:fr65_1807 97b:fr97_1807"
mkdir -p ../data/ho
for X in 57 94 65a 81a 65b 97b; do
  docs=""; 
  for it in 0 1 2; do
    for p in $ALL; do d=${p%%:*}; f=${p##*:}; [ $d = $X ] && continue
      if [ $it = 0 ]; then python -I align.py ../data/g$d.txt ../data/$f.txt ../data/ho/al$d.tsv >/dev/null
      else python -I align.py ../data/g$d.txt ../data/$f.txt ../data/ho/al$d.tsv ../data/ho/k_fb.tsv >/dev/null; fi
    done
    docs=$(for p in $ALL; do d=${p%%:*}; [ $d = $X ] || printf "ho/%s," $d; done | sed 's/,$//')
    python -I consolidate.py $docs ../data/ho/k.tsv >/dev/null
  done
  fx=$(for p in $ALL; do d=${p%%:*}; f=${p##*:}; [ $d = $X ] && echo $f; done)
  for cls in "aligned-multi,aligned+1808" "aligned-multi,aligned+1808,aligned-single" "aligned-multi,aligned+1808,aligned-single,conflict"; do
    python -I mkkey.py ../data/ho/k.tsv ../data/ho/dk.tsv $cls >/dev/null
    echo "$X [$cls] $(python -I $M ../data/ho/dk.tsv ../data/g$X.txt ../data/$fx.txt 1808 100)"
  done
done
