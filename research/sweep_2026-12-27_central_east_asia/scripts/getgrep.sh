#!/bin/bash
# getgrep.sh <outdir> <name> <url> [regex]: fetch one document politely, turn it into text, print the lines around cipher words
O=$1/docs; mkdir -p $O; n=$2; u=$3
re=${4:-'cipher|cypher|cryptogr|cryptic|secret (script|writing|alphabet|letters|characters|code)|coded|encod|Geheims|chiffr|undecipher|unentziffert|déchiffr|тайнопис'}
if [ ! -s $O/$n.txt ]; then
 c=$(curl -sL -m ${T:-100} -A "research-client/1.0" -o $O/$n.bin -w '%{http_code} %{content_type}' "$u"); echo "[$n] $c $(stat -c %s $O/$n.bin)"
 case "$c" in 200*) ;; *) echo "STOP on this host"; exit;; esac
 if head -c 5 $O/$n.bin | grep -q '%PDF'; then pdftotext -layout $O/$n.bin $O/$n.txt; else sed 's/<script.*<\/script>//g;s/<[^>]*>/ /g' $O/$n.bin > $O/$n.txt; fi
fi
echo "words: $(wc -w < $O/$n.txt)"; tr -s ' \n\r\f' ' ' < $O/$n.txt | grep -o -i -E ".{0,160}($re).{0,220}" | head -${MAX:-25}
