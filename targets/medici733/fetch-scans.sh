#!/bin/sh
set -eu
cd "$(dirname "$0")"
base='https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137'
for id in A0001669 A0001670 A0001671 A0001672; do
  curl -fsSL --max-time 30 "$base/$id.ptif/full/max/0/default.jpg" -o "$id.jpg"
done
sha256sum -c source-images.sha256
