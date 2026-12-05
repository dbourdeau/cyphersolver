#!/bin/bash
# fetch_I.sh: 10 full-size scans 0073-0082, plain GET one at a time, 1 s apart; sha256+md5 to FETCH_LOG.txt
cd /home/claude/gsp/I
for n in $(seq 73 82); do s=$(printf '%04d' $n); u="https://iiif.wellcomecollection.org/image/b19695561_${s}.jp2/full/full/0/default.jpg"
 code=$(curl -s -o img/full$s.jpg -w '%{http_code}' "$u"); t=$(date -u +%FT%TZ)
 dim=$(python3 -I -c "from PIL import Image;im=Image.open('img/full$s.jpg');print(f'{im.width}x{im.height}')" 2>/dev/null)
 printf '%s\tGET\t%s\thttp=%s\tbytes=%s\t%s\tmd5=%s\tsha256=%s\n' "$t" "$u" "$code" "$(stat -c %s img/full$s.jpg)" "$dim" "$(md5sum img/full$s.jpg|cut -c1-32)" "$(sha256sum img/full$s.jpg|cut -c1-64)" >> FETCH_LOG.txt
 sleep 1; done
