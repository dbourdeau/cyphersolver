import sys,os; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageOps
# crop_berlin.py PHASE INV VUE SORTIE.jpg x0 y0 x1 y1 [largeur]   (PREREG-BERLIN)
# Fractions de la DOUBLE page HD (NA 2.01.08, 5000 px). Page gauche L = x 0.00-0.51 ; page droite R = x 0.49-1.00.
#  dev     : inv. 255 toutes vues ; inv. 256 toutes vues SAUF 0321-0334 (zone de la lettre tenue à l'écart)
#  chiffre : inv. 256 0325 R, 0326 L+R, 0327 L+R, 0328 L — refusé tant que GELS-BERLIN.sha256 ne contient pas TABLE-BERLIN-HM.tsv
#  clair   : inv. 256 0328 R, 0329 L+R, 0330 L — refusé tant que GELS-BERLIN.sha256 ne contient pas B256-0325-chiffre.txt
D={'255':'/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-255-hd',
   '256':'/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-256-hd'}
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
ph,inv,v,out=sys.argv[1:5]; x0,y0,x1,y1=map(float,sys.argv[5:9]); w=int(sys.argv[9]) if len(sys.argv)>9 else 0
HOLD={'chiffre':{'0325':'R','0326':'LR','0327':'LR','0328':'L'},'clair':{'0328':'R','0329':'LR','0330':'L'}}
g=os.path.join(H,'GELS-BERLIN.sha256'); G=open(g).read() if os.path.exists(g) else ''
if inv not in D: sys.exit('REFUS : inventaire')
if ph=='dev':
    if inv=='256' and 321<=int(v)<=334: sys.exit('REFUS : zone tenue à l écart')
    sides='LR'
elif ph in HOLD and inv=='256' and v in HOLD[ph]:
    if 'TABLE-BERLIN-HM.tsv' not in G: sys.exit('REFUS : table non gelée')
    if ph=='clair' and 'B256-0325-chiffre.txt' not in G: sys.exit('REFUS : chiffre non gelé')
    sides=HOLD[ph][v]
else: sys.exit('REFUS : %s %s %s non autorisé'%(ph,inv,v))
inL=x0>=0.0 and x1<=0.51; inR=x0>=0.49 and x1<=1.0
if not ((inL and 'L' in sides) or (inR and 'R' in sides)): sys.exit('REFUS : moitié non autorisée')
im=Image.open(os.path.join(D[inv],'NL-HaNA_2.01.08_%s_%s.jpg'%(inv,v))).convert('L'); W,Hh=im.size
c=ImageOps.autocontrast(im.crop((int(x0*W),int(y0*Hh),int(x1*W),int(y1*Hh))),cutoff=1)
if w and c.size[0]!=w: c=c.resize((w,int(c.size[1]*w/c.size[0])),Image.LANCZOS)
c.save(out,quality=90); print(out,c.size)
