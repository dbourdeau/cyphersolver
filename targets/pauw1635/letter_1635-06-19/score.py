"""Score of the frozen key on the held-out scans 0356-0357. Rule: ../prereg. Run: python3 -I -B score.py"""
import random,re,os
D=os.path.dirname(os.path.abspath(__file__)); AL='abcdefghiklmnopqrstuwxy'
def rows(f): return [l.rstrip('\n').split('\t') for l in open(os.path.join(D,f),encoding='utf8') if l.strip() and l[0]!='#']
def norm(s):
    s=re.sub(r'[^a-z ]','',s.lower()).replace('ij','y').replace('v','u').replace('j','i'); return s
def numkey(al=AL): return {str(10+3*i+k):c for i,c in enumerate(al) for k in range(3)}
T=rows('key_training.tsv'); i24=[r[0] for r in T].index('11')
INW={r[0]:r[1] for r in T[:i24]}; ALONE_T={r[0]:r[1] for r in T[i24:]}
# standing alone: values of targets/pauw1635/key.tsv, unchanged
ALONE_P={'16':'daer','19':'de','20':'den','209':'den','22':'dese','23':'door','31':'ende','46':'het','51':'in','56':'met','63':'niet',
 '68':'onsen','69':'onsen','71':'op','74':'selffs','77':'soo','80':'te','85':'van','88':'uijt','95':'sijn','1129':'houden','[triangle]':'heere'}
def toks(w): 
    out=[]
    for p in re.findall(r'\[[^\]]+\]|\d+|[a-z]',w):
        out+= [p[i:i+2] for i in range(0,len(p),2)] if p[0].isdigit() else [p]
    return [t for t in out if t!='[curl]']
def dec(w,nk,lk): return ''.join((nk.get(t) or lk.get(t) or '?') for t in toks(w))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
P=rows('pairs.tsv')
def spelled(w): return len(toks(w))>1 and w not in ALONE_T and w not in ALONE_P and not re.fullmatch(r'\d{1,4}|\[[^\]]+\]',w)
def acc(part,nk,lk):
    m=n=0
    for pt,ln,w,c in P:
        if pt==part and spelled(w):
            d=norm(dec(w,nk,lk).replace('?','')) ; L=max(len(toks(w)),len(norm(c))); m+=lcs(d,norm(c)); n+=L
    return m/n,m,n
nk=numkey()
for part,name in (('T','training 0355'),('H','held out 0356-0357')):
    print(name,'words spelled:',sum(1 for r in P if r[0]==part and spelled(r[2])),'numeric rule only: %.3f (%d/%d)'%acc(part,nk,{}),' with letter signs: %.3f (%d/%d)'%acc(part,nk,INW))
for seed in (1635,24121):
    R=random.Random(seed); v=[]
    for _ in range(200):
        a=list(AL);R.shuffle(a); ks=list(INW); vs=[INW[k] for k in ks]; R.shuffle(vs)
        v.append(acc('H',numkey(a),dict(zip(ks,vs)))[0])
    print('seed',seed,'200 shuffled keys: best %.3f mean %.3f'%(max(v),sum(v)/200))
A=dict(ALONE_T); A.update(ALONE_P)
ex=sp=wrong=hole=0; det=[]
def base(s): return norm(s).replace("heeren","heer").replace("heere","heer")
for pt,ln,w,c in P:
    if pt!='H': continue
    if spelled(w):
        d=dec(w,nk,INW)
        if norm(d)==norm(c): ex+=1; k='exact'
        else: sp+=1; k='spelled, differs'
    elif w in A:
        d=A[w]
        if base(d)==base(c) or (w=='46' and c=="t'"): ex+=1; k='exact'
        else: wrong+=1; k='value contradicted'
    else: d='-'; hole+=1; k='no value'
    if k!='exact': det.append('%s\t%s\t%s\t%s\t%s'%(ln,w,d,c,k))
N=ex+sp+wrong+hole
print('held-out ciphered words',N,'exact',ex,'spelled but different',sp,'value contradicted',wrong,'code without value',hole)
print('exact: %.1f%% of all; %.1f%% leaving out codes without value'%(100*ex/N,100*ex/(N-hole)))
print('\n'.join(det))
