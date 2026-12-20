#!/bin/sh
# iterate.sh FB_KEY OUT_TAG
FB=$1; T=$2
for p in "57 fr57" "94 fr94" "65a fr65_1806" "81a fr81_1806" "65b fr65_1807" "97b fr97_1807"; do
  set -- $p
  python -I align.py ../data/g$1.txt ../data/$2.txt ../data/al$1.tsv $FB > /dev/null
done
python -I consolidate.py 57,94,65a,81a,65b,97b ../data/key_$T.tsv
