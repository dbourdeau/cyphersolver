#!/bin/sh
# fetch_locked.sh NNNN [...] -- run from bourdeaux2/. Global mkdir lock so parallel agents never exceed 1 request / 4 s.
for n in "$@"; do
  [ -s scans/$n.jpg ] && { echo "$n exists"; continue; }
  until mkdir data/.fetchlock 2>/dev/null; do sleep 1; done
  u=$(grep "^$n " data/iiif260.txt | cut -d' ' -f2)
  curl -s -A "Mozilla/5.0 (research script)" -o scans/$n.jpg -w "$n %{http_code} %{size_download}\n" "$u/full/5000,/0/default.jpg" | tee -a data/fetch2.log
  sleep 4
  rmdir data/.fetchlock
done
