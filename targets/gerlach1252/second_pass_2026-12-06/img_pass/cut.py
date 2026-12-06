import csv,json,sys,os,numpy as np
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R=list(csv.DictReader(open('../../dudout/p188-207/transcription_p188-207.tsv',encoding='utf-8'),delimiter='\t'))
cfg=json.load(open('pagecfg.json'))
os.makedirs('strips',exist_ok=True)
pages={}
for r in R: pages.setdefault(r['page'],[]).append(r)
only=sys.argv[1:] 
for pg,rows in pages.items():
    if only and pg not in only: continue
    c=cfg[pg]
    im=Image.open(f"scans/{rows[0]['scan']}.jpg").convert('RGB'); W,H=im.size
    n=len(rows); pitch=(c['last']-c['first'])/(n-1)
    marked=[]
    for i,r in enumerate(rows):
        toks=r['tokens'].split()
        mk=[(k+1,t) for k,t in enumerate(toks) if t.endswith('?') or '#' in t]
        if not mk or '{clear}' in r['tokens']: continue
        y=c['first']+pitch*i
        s=im.crop((int(W*.12),int(y-pitch*.72),int(W*.93),int(y+pitch*.72)))
        lab=f"p.{pg} {r['line']}  "+' '.join(f"{k}:{t}" for k,t in enumerate(toks,1))
        marked.append((lab,s,mk))
    per=3
    for k in range(0,len(marked),per):
        g=marked[k:k+per]; sc=0.62
        parts=[]
        for lab,s,mk in g:
            s2=s.resize((int(s.width*sc),int(s.height*sc)),Image.LANCZOS)
            parts.append((lab,s2))
        h=sum(s.height+50 for _,s in parts); w=max(s.width for _,s in parts)
        out=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(out); y=0
        for lab,s in parts:
            d.text((4,y+2),lab[:230],fill='red'); d.text((4,y+14),lab[230:460],fill='red'); d.text((4,y+26),lab[460:690],fill='red'); y+=40; out.paste(s,(0,y)); y+=s.height+10
        out.save(f'strips/p{pg}_{k//per+1}.jpg',quality=88)
    print(pg,len(marked))
