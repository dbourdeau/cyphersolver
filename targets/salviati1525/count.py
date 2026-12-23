#!/usr/bin/env python3
"""Strict count of the cipher words of reading_it.md, and check of the reading against the mechanical decode.
(clear text) is left out. Words are split at blanks only. {probable} and [restored] and [?] all count as holes."""
import re,sys,unicodedata,difflib,os
from decode import key,items
R,K,T=sys.argv[1:4]
def n(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]','',s)
exp={'s.m.ta':'suamaesta','s.s.ta':'suasantita','v.s.':'vostrasignoria'}
def flat(w):
    b=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c)); return exp.get(b.strip('{},;:'),n(w))
k=key(K); tot=[0]*4; dif=[]
print('| page | cipher words | sure | {probable} | [restored] | [?] | strict |\n|---|---|---|---|---|---|---|')
A=B=''
for p in re.split(r'^# ',open(R,encoding='utf8').read(),flags=re.M)[1:]:
    name,txt=p.split('\n',1); name=name.split()[0]
    w=[x for x in re.sub(r'\([^)]*\)',' ',txt).split() if re.search(r'[^\W\d_]|\[\?\]',x)]
    u=[x for x in w if x[:3]=='[?]']; q=[x for x in w if x[0]=='{']; r=[x for x in w if x[0]=='[' and x[:3]!='[?]']; s=len(w)-len(u)-len(q)-len(r)
    for i,v in enumerate((s,len(q),len(r),len(u))): tot[i]+=v
    print(f'| {name} | {len(w)} | {s} | {len(q)} | {len(r)} | {len(u)} | {100*s/len(w):.1f} % |')
    A+=''.join(flat(x) for x in w if x[:3]!='[?]' and x[0]!='[')
    for l in open(os.path.join(T,name+'.txt'),encoding='utf8'):
        for t in items(l.rstrip('\n').split('\t')[1]):
            if t[0] in '(<': continue
            B+=n(k.get(t.lstrip('~')) or '')
N=sum(tot); print(f'| all | {N} | {tot[0]} | {tot[1]} | {tot[2]} | {tot[3]} | {100*tot[0]/N:.1f} % |')
print('\nReading against decode (decode -> reading, letters):')
for o,a,b,c,d in difflib.SequenceMatcher(None,B,A,autojunk=False).get_opcodes():
    if o!='equal': print(f'  ...{B[max(0,a-12):a]}[{B[a:b]} -> {A[c:d]}]{B[b:b+8]}')
