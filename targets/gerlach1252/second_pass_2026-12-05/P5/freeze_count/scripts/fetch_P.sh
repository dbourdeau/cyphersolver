#!/bin/bash
# fetch_P.sh <P folder> : full-size scans of config.json from Wellcome IIIF, plain GET, one at a time, 1 s apart, no retries.
W="$1"; cd "$W" || exit 1; mkdir -p img
python3 -I -c "import json;[print(s,p) for p,s,_ in json.load(open('config.json'))['pages']]" | while read s p; do
  u="https://iiif.wellcomecollection.org/image/b19695561_${s}.jp2/full/full/0/default.jpg"
  t=$(date -u +%FT%TZ); code=$(curl -s -o "img/full${s}.jpg" -w "%{http_code}" "$u")
  if [ -s "img/full${s}.jpg" ]; then sz=$(stat -c %s "img/full${s}.jpg"); sh=$(sha256sum "img/full${s}.jpg" | cut -c1-64); m5=$(md5sum "img/full${s}.jpg" | cut -c1-32)
    px=$(python3 -I -c "from PIL import Image;im=Image.open('img/full${s}.jpg');print(f'{im.width}x{im.height}')" 2>/dev/null)
  else sz=0; sh=-; m5=-; px=-; fi
  printf '%s\tGET %s\thttp=%s\tscan=%s\tpage=%s\tbytes=%s\tpx=%s\tsha256=%s\tmd5=%s\n' "$t" "$u" "$code" "$s" "$p" "$sz" "$px" "$sh" "$m5" >> FETCH_LOG.txt
  sleep 1
done
