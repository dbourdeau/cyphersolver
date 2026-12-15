import sys,os; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageOps, ImageDraw
import numpy as np
# bandes319.py outdir SCAN:SIDE:y0:y1 ...  -> bandes de 3 lignes (HD inv. 319), lignes numérotées en rouge ; copie pour L319-0557 : n'autorise que 0557R et 0558L (moitie chiffre)
HD='/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-319-hd/NL-HaNA_2.01.08_319_%s.jpg'
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for spec in sys.argv[2:]:
    n,side,y0,y1=spec.split(':'); y0=float(y0); y1=float(y1); assert (int(n),side) in ((557,'R'),(558,'L')),'RESERVE L319-0557 : seule la moitie CHIFFRE (0557R, 0558L)'
    im=Image.open(HD%n).convert('L'); W,H=im.size
    x0,x1=(0.02,0.50) if side=='L' else (0.49,0.97)
    c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
    dx0,dx1=(0.12,0.46) if side=='L' else (0.62,0.92)
    a=np.asarray(im.crop((int(dx0*W),int(y0*H),int(dx1*W),int(y1*H)))).astype(float)
    ink=(a<np.percentile(a,50)-50).sum(1); k=31; sm=np.convolve(ink,np.ones(k)/k,'same')
    thr=max(np.percentile(sm,90)*0.15,3); on=sm>thr
    segs=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j]: j+=1
            if j-i>50: segs.append((i,j))
            i=j
        else: i+=1
    cuts=[0]+[(segs[t][1]+segs[t+1][0])//2 for t in range(len(segs)-1)]+[a.shape[0]]
    nl=len(segs); per=3
    for b in range(0,nl,per):
        top=cuts[b]; bot=cuts[min(b+per,nl)]
        band=ImageOps.autocontrast(c.crop((0,top,c.size[0],bot)),cutoff=1).convert('RGB')
        dr=ImageDraw.Draw(band)
        for t in range(b,min(b+per,nl)):
            yc=(segs[t][0]+segs[t][1])//2-top; dr.text((4,yc),'L%02d'%(t+1),fill=(255,0,0))
        band.save(os.path.join(out,'%s%s_L%02d-%02d.jpg'%(n,side,b+1,min(b+per,nl))),quality=90)
    print(n,side,'lignes:',nl)
