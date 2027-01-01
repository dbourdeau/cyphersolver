# iapg.sh ITEM MANIFEST_INDEXES...: fetch page images of archive.org item via its IIIF manifest
I=$1; W=$2; shift 2; T=/tmp/claude-0/s/285542918479/scratchpad; cd $T/tool; mkdir -p $T/pg/$I
M=$(python3 pf.py "https://iiif.archive.org/iiif/$I/manifest.json" 2>/dev/null|tail -1)
for n in "$@"; do U=$(python3 -I -c "
import json;d=json.load(open('$M'));print(d['items'][$n]['items'][0]['items'][0]['body']['service'][0]['id'])"); timeout 90 python3 pf.py "$U/full/$W,/0/default.jpg" $T/pg/$I/$(printf %04d $n).jpg; done
