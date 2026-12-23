"""Mesure indicative (apres coup) : clair de A remplace mot a mot par celui de L2, meme decoupage en lignes. Usage : mesure_L2.py dossier_L2 cle1.tsv cle2.tsv ..."""
import re,sys,os,difflib,random,tempfile,contextlib,io
P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P)
sys.argv,ARG=[sys.argv[0],sys.argv[1]],sys.argv[2:]
with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):import compare_clair as cc
from accord import lire
from apprendre import norm
from mesure import cle,score
# ecarts de mise en page ou de crochets, non repris : (vue, page, mots de L2)
SAUF={('102','L','au dessus'),('138','L',''),('125','L',''),('088','L','')}
def lignes(v):
    Z=cc.l2(v)
    if v=='081':Z={'R':Z.get('L') or Z.get('R')}
    out=[]
    R=lire('A',v)
    for p in 'LR':
        r=[x for x in R if x[0][-1]==p]
        W=[(w,i) for i,(_,c,_) in enumerate(r) for w in re.findall(r'[a-z0-9]+',norm(re.sub(r'\[[^]]*\]',' ',c)))]
        L=[[] for _ in r];a=[w for w,_ in W];z=Z.get(p,[])
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,z,False).get_opcodes():
            if t=='equal' or (v,p,' '.join(z[j1:j2])) in SAUF or ''.join(a[i1:i2])==''.join(z[j1:j2]):
                for w,i in W[i1:i2]:L[i].append(w)
            else:
                i=W[i1][1] if i1<len(W) else len(r)-1
                L[i]+=z[j1:j2]
        out+=[(x[0],' '.join(l),x[2]) for x,l in zip(r,L)]
    return out
if __name__=='__main__':
    D=[]
    for v in '042 070 071 138 154 211'.split():
        r=lignes(v);D.append(([[x.strip('?~') for x in g] for _,_,g in r],[re.sub('[^a-z0-9]','',c) for _,c,_ in r]))
    for f in ARG:
        K=cle(f);ok,n=score(D,K);R=random.Random(1799);gs=list(K);u=[K[g] for g in gs];P=[]
        for _ in range(200):
            R.shuffle(u);a,b=score(D,dict(zip(gs,u)));P.append(a/b)
        print(os.path.basename(f),'clair L2, groupes A :',ok,n,'%.3f'%(ok/n),'temoins max %.3f'%max(P))
