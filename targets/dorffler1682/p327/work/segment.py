"""words.txt from the segmentation below; fails if a word does not equal the key's output of its groups."""
import re
key={}
for f in('../../key.tsv','../../key_corrections.tsv'):
  for l in open(f):
    p=l.rstrip('\n').split('\t')
    if l[0]!='#' and p[0].isdigit(): key[p[0]]=p[1]
W={}
W['326L']='''welches aller frantzössche und brandenburgsche intriraun?Intriguen derer ministri nichts unterlassen umb zu verhindern damit mag?die zwischen?zwischen de?dem
kayser und hiesiger republ?Republique befurchtende alliance ihren efect nicht erlage?erlange der könig resoluirt ist dass pospote?Pospolite ruszenie oder allgemeine aufboth ausszuschreiben selbst felde?zu_Felde zu gehen und comitia equestria zu halten
partialite die hexlwamste?heilsamste consilia hinterrieben?hintertrieben und fremder potentaten interessa!interesse ihres eigene?eigenen uaterlandess ia ihrer list!selbst eigenen wollfarth fürgezoge?fürgezogen nicht zum besten fahren dorften
verderblic_?verderblichen partialiteten noch gar frisches beyspiel anzuzien?anzuziehen nicht nogang!umbgang
der könig als er die königsbergsche _st?Post uisitiren lassen unter andern ein screiben?schreiben gefunden welche_?welches der cron schatzmeister morstin nach franckreich an _?den könig anderer relation aber zu folge an
meist in c_fren?Chifren geschrieben der cron schazmeister zu schlosse zum könig gekommen hat er den brief gezei_t?gezeigt und zu lesen gegeben welches der cron schazmeister auch gethan chifre kommen blieb er stehen dess königs weitern befehl
wissen _?was darinnen enthalten seyn wurde weil ers geschriebe?geschrieben gab er zur antwort er konte es nicht die chifre von _?Hause*'''
W['327']='''nwurde* actiuitet und wissenschabut!Wissenschafft were wurde er ihm als ein alter f_nd?Freund gantz anders gerathen haben ihre posten zu unterschiedlichen mahlen _sitiret?visitiret ihnen zu uiel dass man
vorgangige erinnerung ab exeqtione?executione angefangen dass es der könig dem brandenburgschen residenten wichert unterschiedlichen mahlen andeuten lassen nachdem der königen?königlichen post mercklicher schade zuwachst
der woywode von posen dux et caput factionis brandenburgicasi?Brandenburgicae'''
# tokens that are only a stump of a number (the rest is in the binding) print as _
C=[l.strip().split(' | ') for l in open('consensus.txt')]
STUMP={'9~','11~','3~','4~','2~','12~','1~'}
def val(t):
  if t in STUMP: return '_'
  return key.get(t.rstrip('~'),'')
out=['# page\tn\tgroups\tkey output\tstatus\twanted (from the sense or the clerk)'];tot={}
for pg in W:
  s=[(i,t) for i,b in C if i.startswith(pg) for t in b.split('.')];k=0;n=0;c=dict(sure=0,slip=0,hole=0,split=0)
  for w in W[pg].split():
    split=w.endswith('*');w=w.rstrip('*');m=re.match(r'([^!?]*)([!?]?)(.*)',w);tg,fl,wa=m.groups();tg=re.sub(r'_1$','_',tg)
    st=k;a=''
    while a!=tg:
      if k>=len(s) or not tg.startswith(a): raise SystemExit(f'{pg} {w}: have {a!r} at {s[st:k+1]}')
      a+=val(s[k][1]);k+=1
    kind='split' if split else {'':'sure','!':'slip','?':'hole'}[fl];c[kind]+=1;n+=1
    out.append('\t'.join([s[st][0],str(n),'.'.join(t for _,t in s[st:k]),a,kind,wa.replace('_',' ')]).rstrip())
  if k!=len(s): raise SystemExit(f'{pg}: left {s[k:]}')
  tot[pg]=c;N=c['sure']+c['slip']+c['hole'];print(pg,c,'words',N,'sure',round(c['sure']/N,4),'with slips',round((c['sure']+c['slip'])/N,4))
open('words.txt','w').write('\n'.join(out)+'\n')
a=sum(t['sure'] for t in tot.values());b=sum(t['slip'] for t in tot.values());h=sum(t['hole'] for t in tot.values());print('both',a,b,h,a+b+h,round(a/(a+b+h),4),round((a+b)/(a+b+h),4))
