# MIT licence. Frozen alignment script of ALIGN-FER-01 (align.py), unchanged except the paths. Run from the target folder: python scripts/align_blind.py
import sys,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from decode import KEY,toks
import os; B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
M={}
for ln in open(B+'blind/LABEL_MAP_v1.0.tsv'):
    if ln.startswith('#') or not ln.strip(): continue
    a,b,_=ln.rstrip('\n').split('\t'); M[a]=b
ours=dict((k,[t for t in v if t!='CLEAR']) for k,v in toks(B+'transcription/R1119_transcription_v1.0.txt'))
txt=open(B+'blind/BLIND_TRANSCRIPTION_v1.0.md').read()
blk=txt.split('## 4.')[1].split('```')[1]
blind={}
for ln in blk.strip().split('\n'):
    k,b=ln.split(':',1); b=re.sub(r'\{[^}]*\}',' ',b).split('(')[0] if k!='G' else re.sub(r'\{[^}]*\}',' ',b)
    blind[k]=[t for t in b.split() if re.fullmatch(r'M\d|S\d\d|\?',t)]
EXP={
'A':"? i n t e n d o l a ? f i r m ? t i o n e d ? u c a t i c i n q u ?".split(),
'B':"e m i ? ? ? a".split(),
'D':"? ? i l CON t e b e r n a r d i n o m a d i c t o l a i n t r ? t a d e s t r i g o n i o".split(),
'E':"n o n p a ss ? r e u i n t e m i ? ? i a d u c a t i".split(),
'F':"? ? ? o u o s t r o s o p r a t ? l e i n t r a t a ?".split()}
def nw(a,b):  # a=blind mapped, b=ours; match 2, mismatch -1, gap -2
    n,m=len(a),len(b); S=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): S[i][0]=-2*i
    for j in range(m+1): S[0][j]=-2*j
    for i in range(1,n+1):
        for j in range(1,m+1):
            s=2 if a[i-1]==b[j-1] else (0 if a[i-1]=='?' else -1)
            S[i][j]=max(S[i-1][j-1]+s,S[i-1][j]-2,S[i][j-1]-2)
    i,j,out=n,m,[]
    while i or j:
        s=2 if i and j and a[i-1]==b[j-1] else (0 if i and j and a[i-1]=='?' else -1)
        if i and j and S[i][j]==S[i-1][j-1]+s: out.append((i-1,j-1)); i-=1; j-=1
        elif i and S[i][j]==S[i-1][j]-2: out.append((i-1,None)); i-=1
        else: out.append((None,j-1)); j-=1
    return out[::-1]
tot=dict(agree=0,dis=0,unc=0,bonly=0,oonly=0); dis=[]; Sb=Eb=Nb=0; bl_out={}
for k in 'ABCDEFG':
    bt=blind.get(k,[]); ot=ours.get(k,[]); mb=[M[t] for t in bt]
    al=nw(mb,ot) if ot else [(i,None) for i in range(len(bt))]
    c=dict(agree=0,dis=0,unc=0,bonly=0,oonly=0); dec=''
    for i,j in al:
        if i is not None and j is not None:
            if bt[i]=='?': c['unc']+=1; tag='?'
            elif mb[i]==ot[j]: c['agree']+=1; tag='='
            else: c['dis']+=1; tag='X'; dis.append((k,i,j,bt[i],mb[i],ot[j]))
        elif i is None: c['oonly']+=1; dis.append((k,None,j,'-','-',ot[j]))
        else: c['bonly']+=1; dis.append((k,i,None,bt[i],mb[i],'-'))
        if i is not None and bt[i]!='M1' and bt[i]!='M2':
            v=KEY.get(mb[i]); e=EXP[k][j] if (j is not None and k in EXP) else None
            dec+= v if v else '['+bt[i]+']'
            if v is None: Nb+=1
            elif v==e: Sb+=1
            else: Eb+=1
    bl_out[k]=dec
    print(k,'blind',len(bt),'ours',len(ot),c); [tot.__setitem__(x,tot[x]+c[x]) for x in c]
print('TOTAL',tot)
for d in dis: print('DIS row %s blind#%s ours#%s  blind %s(->%s)  ours %s'%d)
print('KEY on blind: S',Sb,'E',Eb,'N',Nb,'sum',Sb+Eb+Nb)
for k,v in bl_out.items(): print(k,v)
