"""fusion.py : COPIE-1 + décisions de l'arbitre -> R9608_signs.txt (avant tout décodage)."""
import re
L={}
for l in open('COPIE-1.txt',encoding='utf-8'):
    m=re.match(r'(9[67][rv]\.\d\d)\s+(.*)',l)
    if m: L[m[1]]=m[2].strip()
def r(k,a,b):
    assert L[k].count(a)==1,(k,a,L[k]); L[k]=L[k].replace(a,b)
forme=r'\[forme:[^\]]*\]\??'
r('96r.04','B=?','qq?'); r('96r.04','gin?','gq? m?'); r('96r.28','gin?','gq? m?'); r('97r.09','gin?','gq m')
for k in ('96r.17','96v.06','97r.03'): L[k]=re.sub(forme,'Bz',L[k])
for k in ('96v.08','97r.22'): L[k]=re.sub(r'\s*'+forme+r'(\s\?)?','',L[k])
r('96v.29','qq hk?','qq')
for k,a in (('97r.02','ql?'),('97r.12','ql?'),('97r.16','dd?'),('96r.18','yom?'),('96r.07','pef?'),('97r.01','Zt?')): r(k,a,{'97r.12':'qp'}.get(k,a[:-1]))
r('96r.26','xu?','xa?'); r('97r.06','3? hk?','3 hk')
with open('R9608_signs.txt','w',encoding='utf-8') as f:
    f.write("# R9608 = Alonso Sánchez to Charles V, Venice, 21 May 1522 (RAH Salazar 9/24 ff. 96r-97r; DECODE R9608, 2 images).\n# Copied by sign shape, blind to the key, by two AI agents (1,617 of 1,638 tokens agree, 98.7 %); 16 differences settled on the image by a third.\n# Labels: outils/tables.py + tables2.py. '=' clear word, '?' doubtful form. Page 97p = 97r ll. 19-22 (postscript, outside the held-out page).\n")
    for k in sorted(L): f.write((k.replace('97r','97p') if k>='97r.19' else k)+' '+re.sub(r'\s+',' ',L[k])+'\n')
