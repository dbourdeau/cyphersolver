#!/usr/bin/env python3
"""bod_sheets.py OUTDIR COLLECTION [K]: Bodleian IIIF collection, last K written pages of each book, sheets of 8 images.
Uses the shared polite fetcher. Prints shelfmark, date, language, page labels."""
import sys,json,re,os; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
from PIL import Image,ImageDraw
o,col=sys.argv[1:3]; K=int(sys.argv[3]) if len(sys.argv)>3 else 2; os.makedirs(o,exist_ok=True)
A=[]
for m in json.load(open(get('https://iiif.bodleian.ox.ac.uk/iiif/collection/'+col)))['manifests']:
    try:
        d=json.load(open(get(m['@id']))); M={}
        for x in d.get('metadata',[]): M.setdefault(str(x['label']),str(x['value']))
        cs=[c for c in d['sequences'][0]['canvases'] if re.search(r'\d',c['label']) and not re.search('flyleaf|board|spine|ruler|colour',c['label'],re.I)] or d['sequences'][0]['canvases']
        print(m['label'].replace('Bodleian Library ',''),'|',M.get('Title','')[:70],'|',M.get('Date Statement'),'|',M.get('Language'),'|',len(cs),[c['label'] for c in cs[-K:]],flush=True)
        for c in cs[-K:]:
            q=get(c['images'][0]['resource']['service']['@id']+'/full/1000,/0/default.jpg')
            if q: A.append((m['label'][17:]+' '+c['label'],q))
    except Exception as e: print(m['label'],'ERR',e,flush=True)
for s in range(0,len(A),8):
    I=[(l,Image.open(q).convert('RGB')) for l,q in A[s:s+8]]
    for _,i in I: i.thumbnail((1000,900))
    R=[max(i.size[1] for _,i in I[r:r+2])+24 for r in range(0,len(I),2)]
    S=Image.new('RGB',(2000,sum(R)),'white'); d=ImageDraw.Draw(S)
    for j,(l,i) in enumerate(I): x,y=(j%2)*1000,sum(R[:j//2]); S.paste(i,(x,y+24)); d.text((x+8,y+6),l,fill='red')
    S.save(f'{o}/b{s//8:02d}.jpg',quality=80)
print('done',len(A))
