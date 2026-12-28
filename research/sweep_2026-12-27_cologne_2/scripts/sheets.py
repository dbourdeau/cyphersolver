# contact sheets: 4 pages (2x2) per sheet, 1000 px high each; python py/sheets.py  -> prints new sheets
import json,os,re,sys,glob,time
from PIL import Image,ImageDraw,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
Q=[l.rstrip('\n').split('\t') for l in open('q.tsv',encoding='utf8')]
def name(r): return 'K'+re.sub(r'\W','',r[1].replace('Cod.',''))
done=set(open('sheets.lst').read().split()) if os.path.exists('sheets.lst') else set()
fin=set(x.split()[0] for x in open('get.log',encoding='utf8') if x.startswith('K'))
H=1000
for r in Q:
    n=name(r); mf=f'man/{r[0]}.json'
    if not os.path.exists(mf): continue
    C=json.load(open(mf,encoding='utf8'))['sequences'][0]['canvases']
    F=[f for f in sorted(glob.glob(f'im/{n}_*.jpg')) if os.path.basename(f) not in done and time.time()-os.path.getmtime(f)>15]
    if n not in fin and '83-II' not in r[1]: continue
    if '83-II' in r[1] and not '--all' in sys.argv: F=F[:len(F)//4*4]
    for i in range(0,len(F),4):
        g=F[i:i+4]; ims=[]
        for f in g:
            im=Image.open(f).convert('RGB'); im=im.resize((int(im.width*H/im.height),H),Image.LANCZOS)
            k=int(f[-8:-4]); d=ImageDraw.Draw(im); d.rectangle((0,0,150,16),fill='white'); d.text((3,2),f"{n} {k} {C[k].get('label','')}",fill='red'); ims.append((im,k))
        w=max(a.width for a,_ in ims)
        s=Image.new('RGB',(2*w+6,2*H+6),'black')
        for j,(a,_) in enumerate(ims): s.paste(a,((j%2)*(w+6),(j//2)*(H+6)))
        o=f'sh/{n}_{ims[0][1]:04d}.jpg'; s.save(o,quality=88)
        open('sheets.lst','a').write(''.join(os.path.basename(f)+'\n' for f in g))
        print(o,' '.join(f"{k}={C[k].get('label','')}" for _,k in ims))
