#!/bin/bash
# usage: getmax.sh listfile outdir n1 n2 ...   (polite, sequential)
l=$1; d=$2; shift 2; mkdir -p "$d"
for n in "$@"; do h=$(awk -v n=$n '$1==n{print $2}' "$l"); f=$(printf "%s/s%03d.jpg" "$d" "$n"); [ -s "$f" ] && continue
 code=$(curl -s -o "$f" -w "%{http_code}" "https://photos.szukajwarchiwach.gov.pl/${h}_max"); [ "$code" != "200" ] && echo "FAIL $n $code"; sleep 0.6; done
