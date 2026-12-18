import os,sys,random
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('../../../..').resolve()))
from lang import lm
from positions import read as lines
T=lines('wff')
for l in ['fr','en','de']:
 mod=l+'-modern'
 v=[lm.load(mod,order=i,spaces=False).lp for i in range(1,5)]
 np.exp(v[0]).astype(np.float32).tofile(l+".prior")
 # combine conditional probabilities at all positions with a small lower order smoothing
 x=np.log(np.exp(v[-1])*.82+np.tile(np.exp(v[-2]),26)*.15+np.tile(np.exp(v[-3]),26**2)*.03)
 (x+.18*np.tile(v[-2],26)+.10*np.tile(v[-3],26**2)+.04*np.tile(v[-4],26**3)).astype(np.float32).tofile(l+'.table')
for n,s in [('fr','Le soleil se cachait derriere les arbres et les dernieres lueurs du soir se refletaient encore dans le ruisseau. Les jeunes femmes assises sur la rive ne savaient pas que dans les feuillages de la foret un homme observait les baigneuses. Elles avaient pose leurs vetements sur la pierre blanche et elles ne se doutaient de rien.'),('en','As he walked through the garden he found that the young ladies were sitting by the water in the shade of the trees and talking among themselves. They did not know that the king was looking at them from the other side of the stream behind the branches of the old oak and that he was falling in love with one of them without even knowing her name.'),('de','Die jungen Frauen hatten ihre Kleider auf den Felsen gelegt und waren im Begriff in den kleinen See zu steigen. Sie wussten nicht dass der Konig auf der anderen Seite des Wassers hinter den Zweigen eines alten Baumes verborgen stand und sie beobachtete als die Sonne hinter den Bergen verschwand und das Wasser wieder ganz ruhig wurde.')]:
 text=lm.norm(s,'modern',False); r=random.Random(15)
 k=list(range(1,27));r.shuffle(k);i=0
 with open(n+'.ctrl','w') as f,open(n+'.answer','w')as g:
  for t in T:
   st=text[i:i+len(t)];i+=len(t)
   print(*[k[ord(c)-97] for c in st],file=f);print(st,file=g)
