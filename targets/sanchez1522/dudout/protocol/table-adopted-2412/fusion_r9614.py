"""COPIE-1 with the arbiter's tokens; clear words keep copy 1. Code groups written with a cedilla (cem, cig, ci) are given with a plain c. Struck signs left out."""
import re
def J(s): return re.findall(r'\{biffé|\[[^\]]*\]\??|\^\[|\^\]|\S+',s)
A={f[0]:f for f in (l.rstrip('\n').split('\t') for l in open('R9614_ARBITRE.tsv',encoding='utf-8')) if re.match(r'\d\d$',f[0])}
E={}
for l in open('R9614_ECARTS.txt',encoding='utf-8'):
    n=l[:2]
    if n in A: E[n]=l.rstrip('\n')
assert set(A)==set(E),set(E)^set(A)
out=['# R9614 = Alonso Sánchez to Charles V, Venice, 18 June 1522, second cipher copy (RAH Salazar 9/24 ff. 208r-210v; DECODE R9614).','# Copied by sign form, blind to the key, by two AI agents; differences settled on the image by a third. Labels: ../sign_table_forms.tsv.','# "=" clear word; "?" doubtful form; [..] unread; the interlinear xig of 208v.08 is placed where it enters the line.']
done=set()
for l in open('R9614_COPIE-1.txt',encoding='utf-8'):
    m=re.match(r'(\d+[rv]\.\d\d)\s*(.*)',l)
    if not m: continue
    r,t=m[1],J(m[2]); pos=0
    for n,e in sorted(E.items()):
        if ' | %s | '%r not in e: continue
        ctx=J(re.search(r'après « (.*?) »',e)[1]); q=re.search(r'\| 1: (.*?) \| 2: ',e); old=J(q[1] if q else re.search(r'les deux : (\S+)',e)[1])
        for i in range(pos,len(t)):
            if t[i:i+len(old)]==old and t[max(0,i-len(ctx)):i]==ctx: break
        else: raise SystemExit('introuvable '+e)
        new=J(A[n][2]); t[i:i+len(old)]=new; pos=i+len(new); done.add(n)
    s=' '.join(t); s=re.sub(r'\{biffé.*?\}','',s); s=re.sub(r'\[forme:[^\]]*\]\??','[..]',s).replace('^[','').replace('^]','')
    s=' '.join(x if x[0]=='=' else x.replace('ç','c') for x in s.split()); out.append(r+' '+s)
assert done==set(A),set(A)-done
open('R9614_forms_signs.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
