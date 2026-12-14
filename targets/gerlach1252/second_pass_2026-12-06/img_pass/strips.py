import csv,json,sys,numpy as np
from PIL import Image,ImageDraw
R=list(csv.DictReader(open('../../dudout/p188-207/transcription_p188-207.tsv',encoding='utf-8'),delimiter='\t'))
pages={}
for r in R: pages.setdefault(r['page'],[]).append(r)
import os; os.makedirs('strips',exist_ok=True)
Image.MAX_IMAGE_PIXELS=None
info={}
for pg,rows in pages.items():
    scan=rows[0]['scan']; im=Image.open(f'scans/{scan}.jpg').convert('RGB'); W,H=im.size
    a=np.asarray(im.convert('L'),dtype=np.float32)
    ink=(a<110)
    # text column: columns with ink density
    colsum=ink[int(H*.1):int(H*.9)].sum(axis=0)
    x0=int(W*.12); x1=int(W*.95)
    sm=np.convolve(ink[:,int(W*.3):int(W*.85)].sum(axis=1).astype(float),np.ones(31)/31,mode='same')
    thr=sm[int(H*.05):int(H*.95)].max()*.08
    rowsInk=np.where(sm>thr)[0]; rowsInk=rowsInk[(rowsInk>H*.04)&(rowsInk<H*.96)]
    top,bot=int(rowsInk.min()),int(rowsInk.max())
    n=len(rows); pitch=(bot-top)/(n)
    info[pg]={'scan':scan,'top':top,'bot':bot,'n':n,'pitch':pitch,'W':W,'H':H}
    print(pg,scan,W,H,top,bot,n,round(pitch))
json.dump(info,open('pageinfo.json','w'))
