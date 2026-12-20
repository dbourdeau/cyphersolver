#!/bin/sh
# fetch2.sh NNNN [NNNN...] -- IIIF full image 5000px wide, >=3.5 s between requests; run from bourdeaux2/
for n in "$@"; do
  [ -s scans/$n.jpg ] && continue
  u=$(grep "^$n " data/iiif260.txt | cut -d' ' -f2)
  curl -s -A "Mozilla/5.0 (research script)" -o scans/$n.jpg -w "$n %{http_code} %{size_download}\n" "$u/full/5000,/0/default.jpg"
  sleep 3.5
done
