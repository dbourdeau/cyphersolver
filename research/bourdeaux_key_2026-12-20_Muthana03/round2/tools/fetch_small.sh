#!/bin/sh
# small (500 px) IIIF views of every scan, one request per 3 s
for n in $(cut -d' ' -f1 data/iiif260.txt); do
  [ -s scans/sm/$n.jpg ] && continue
  grep -qx $n data/th_ok.txt && continue
  u=$(grep "^$n " data/iiif260.txt | cut -d' ' -f2)
  curl -s -A "Mozilla/5.0 (research script)" -o scans/sm/$n.jpg -w "$n %{http_code}\n" "$u/full/500,/0/default.jpg"
  sleep 3
done
