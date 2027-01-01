#!/usr/bin/env python3
"""vat_sheets.py OUTDIR N,N,...: Vatican Syriac, last five folio pages of each book, one contact sheet a book.
Uses the shared polite fetcher (10 s a request on digi.vatlib.it)."""
import sys,json,re,os; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
from PIL import Image,ImageDraw
o=sys.argv[1]
for n in sys.argv[2].split(','):
    try:
        if os.path.exists(f'{o}/s{n}.jpg'): continue
        p=get(f'https://digi.vatlib.it/iiif/MSS_Vat.sir.{n}/manifest.json',f'{o}/m{n}.json')
        if not p: print(n,'no manifest',flush=True); continue
        cs=json.load(open(p))['sequences'][0]['canvases']; f=[c for c in cs if re.match(r'^\d+[a-z]*\.?[rv]',c['label'].strip()) and '.[' not in c['label']]
        g=[c for c in cs if re.match(r'^\d+$',c['label'].strip())]  # paged, not foliated
        if len(g)>len(f): f=g
        if not f: f=cs[4:-10]
        num=lambda c:int(re.match(r'\d+',c['label'].strip()).group())
        if re.match(r'\d',f[0]['label'].strip()): i=max((j for j in range(len(f)) if num(f[j])<=2*len(f)),key=lambda j:(num(f[j]),j)); sel=f[max(0,i-4):i+1]
        else: sel=f[-5:]
        W=1000; ims=[]
        for c in sel:
            u=c['images'][0]['resource']['service']['@id']; k=re.sub(r'\W','_',c['label'])
            q=get(f'{u}/full/{W},/0/default.jpg',f'{o}/{n}_{k}.jpg')
            if q: ims.append((c['label'],Image.open(q).convert('RGB')))
        h=max(i.size[1] for _,i in ims); S=Image.new('RGB',(W*3,(h+30)*2),'white'); d=ImageDraw.Draw(S)
        for j,(l,i) in enumerate(ims): x,y=(j%3)*W,(j//3)*(h+30); S.paste(i,(x,y+30)); d.text((x+10,y+8),f'Vat.sir.{n} {l}',fill='red')
        S.save(f'{o}/s{n}.jpg',quality=80); print(n,len(cs),[c['label'] for c in sel],flush=True)
    except Exception as e: print(n,'ERR',e,flush=True)
