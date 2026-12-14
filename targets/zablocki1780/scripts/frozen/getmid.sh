#!/bin/bash
# usage: getmid.sh listfile outdir from to
while read n h; do
  [ "$n" -lt "$3" ] && continue; [ "$n" -gt "$4" ] && break
  f=$(printf "%s/s%03d.jpg" "$2" "$n"); [ -s "$f" ] && continue
  code=$(curl -s -o "$f" -w "%{http_code}" "https://photos.szukajwarchiwach.gov.pl/${h}_mid")
  [ "$code" != "200" ] && echo "FAIL $n $code"
  sleep 0.4
done < "$1"
