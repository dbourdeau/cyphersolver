#!/bin/sh
# Fetch the CEHM visor scans of the 19 letters, one request at a time, 2 s apart, until a 404.
cd "$(dirname "$0")/../scans"
for id in 6.614.1 6.620.1 7.631.2 7.632.1 7.638.1 7.647.2 7.648.1 7.648.2 7.656.2 7.661.2 7.664.2 7.674.1 7.675.1 7.679.1 7.687.2 7.699.2 7.702.2 7.706.1 7.717.1; do
  p=$(echo $id | tr . /)
  for n in 0001 0002 0003 0004 0005 0006 0007 0008 0009 0010; do
    f=DCXXI.$id.$n.jpg
    if [ -s $f ]; then continue; fi
    code=$(curl -s -o $f -w '%{http_code}' "https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/$p/$f")
    sleep 2
    if [ "$code" != "200" ]; then rm -f $f; echo "$id $n -> $code"; break; fi
    echo "$f ok"
  done
done
