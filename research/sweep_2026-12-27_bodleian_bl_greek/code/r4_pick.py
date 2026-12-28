"""Round 4: write "URL OUTFILE" lines for named canvases of a downloaded IIIF manifest.
usage: python3 r4_pick.py <manifest.json> <prefix> <width> <label> [label...]  (prints lines)"""
import sys,json,re
m,pre,w=sys.argv[1:4]; labs=sys.argv[4:]
C=json.load(open(m))['sequences'][0]['canvases']
for c in C:
    if c['label'] in labs:
        iid=c['images'][0]['resource']['service']['@id']; lab=re.sub(r'[^A-Za-z0-9]+','_',c['label']).strip('_')
        print(f"{iid}/full/{w},/0/default.jpg img/{pre}__{lab}.jpg")
