#!/usr/bin/env python3
"""iaimg.py ID LEAF[,LEAF] [region] [size] -> jpg through archive.org IIIF manifest"""
import sys,json; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
i,ls=sys.argv[1:3]; reg=sys.argv[3] if len(sys.argv)>3 else 'full'; sz=sys.argv[4] if len(sys.argv)>4 else '1400,'
m=json.load(open(get(f'https://iiif.archive.org/iiif/{i}/manifest.json')))
its=m['items']
for l in ls.split(','):
    b=its[int(l)]['items'][0]['items'][0]['body']['id']
    o=f'{i}_{l}_{reg.replace(",","-").replace(":","")}.jpg'
    print(len(its), get(b.replace('/full/max/',f'/{reg}/{sz}/'),o))
