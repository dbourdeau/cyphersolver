"""Strips for the places the count asks to be looked at (one digit from the value the word needs): reads ../LOOKS.txt lines 'page run group'."""
import sys,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import strips as S, collate as Q
H=Q.H; P=H.parent/'kirchmann_papers_2026-12-21/work_t'
F=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22); T=[]
def ours(p):
    L=open(P/f'{p}_settled.tsv').read().rstrip('\n').split('\n'); h=L[0].split('\t'); o=[]
    for l in L[1:]:
        c=dict(zip(h,l.split('\t')))
        for i,g in enumerate(c['numbers'].split()): o.append((g,c['run_no'],i))
    return o
for l in open(H/'LOOKS.txt'):
    p,r,g=l.split()[:3]
    if p=='0044R' or p not in S.ST: continue
    a,b=ours(p),Q.hread(p); al=dict((i,j) for i,j in Q.align(a,b) if i is not None)
    i=next(k for k,x in enumerate(a) if x[1:]==(r,int(g))); j=al[i]
    ln=b[j][1]; row=S.frac(p,ln,0,0).replace('^(','').replace(')^','').split(); k=sum(1 for x in b[:j] if x[1]==ln)
    best=[q for q,t in enumerate(row) if t!='='][k]
    wt=[6.0 if t=='=' else len(t.strip('x~'))+0.8 for t in row]; q=sum(t=='=' for t in row); rest=max(3.0,(62-sum(w for w,t in zip(wt,row) if t!='='))/q) if q else 0
    wt=[rest if t=='=' else w for w,t in zip(wt,row)]
    lo,hi={'0081L':(740,1420),'0081R':(600,1290)}.get(p,((370,1430) if p in '0084L 0085L 0086L 0087L 0089L 0092L 0094L 0095L'.split() else (130,1420) if p[4]=='L' else (40,1060) if p>='0083R' and p!='0110R' else (20,1310)))
    x=lo+(sum(wt[:best])+wt[best]/2)/(62 if q==0 and len(row)<9 else sum(wt))*(hi-lo)
    try: s=S.strip(p,ln,x)
    except IndexError: print('no',l); continue
    T.append((f"{p} r{r} g{g} H line {ln}: {' '.join(x[0] for x in a[max(0,i-3):i])} [{a[i][0]}] {' '.join(x[0] for x in a[i+1:i+4])}   H: {b[j][0]}",s))
for i in range(0,len(T),8):
    t=T[i:i+8]; W=t[0][1].width; h=t[0][1].height+26; C=Image.new('L',(W,h*len(t)),255); d=ImageDraw.Draw(C)
    for k,(n,s) in enumerate(t): C.paste(s,(0,k*h+26)); d.text((4,k*h),n,fill=0,font=F)
    C.save(H/f'strips/l{i//8}.png'); 
for n,_ in T: print(n)
