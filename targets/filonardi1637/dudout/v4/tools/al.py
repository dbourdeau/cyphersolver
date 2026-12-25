# Alignement complet chiffre <-> dechiffrement d'epoque, EM-Viterbi. N'ouvre jamais holdout-f188.
import sys,re,os,json,math,unicodedata
from collections import defaultdict,Counter
MS=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,MS+'/tools/v2'); sys.dont_write_bytecode=True
from data import cipher_segments
def clean(x):
    x=re.sub(r'\{barré ?:[^}]*\}','',x); x=re.sub(r'\{interligne ?:[^}]*\}','',x)
    return x.replace('(?)','').replace('[','').replace(']','').replace('…','')
def nw(x):
    """lettres normalisees + ensemble des fins de mots"""
    x=clean(x).lower(); x=''.join(c for c in unicodedata.normalize('NFD',x) if not unicodedata.combining(c)).replace('j','i').replace('v','u')
    P='';E=set()
    for w in re.findall(r'[a-z]+',x): P+=w; E.add(len(P))
    return P,E
def txt(p,pre): return re.sub(r'(\w)- (\w)',r'\1\2',' '.join(l.rstrip('\n').split('\t',1)[1].strip() for l in open(MS+'/'+p,encoding='utf-8') if re.match('^'+pre+r'\.\d\d\t',l)))
def pairs():
    R=[]; s=open(MS+'/fiche/stream-f92-v1.txt').read().split('|'); T=txt('transcription/CLAIR-f93r-v1.txt','93r')
    a=T.index('del 1592');b=T.index('come avvisai');c=T.index('con la recusatione');d=T.index('del 1572')
    for i,p in enumerate([T[:a],T[a+8:b],T[c+6:d],T[d+8:]]): R.append(('92.%d'%i,s[i],p))
    N=[x for k,x in cipher_segments([(MS+'/test-f87/C_f87r.txt','87r'),(MS+'/test-f87/D_f87v.txt','87v')]) if k=='N']
    R.append(('87',N[0],txt('test-f87/CLAIR-f88r-v1.txt','88r')))
    N=[x for k,x in cipher_segments([(MS+'/construction-f174/T_f174r.txt','174r')]) if k=='N']
    T=txt('construction-f174/CLAIR-f174v-v1.txt','174v')
    a=T.index('il che non posso');b=T.index('assente esso')+7;c=T.index('haurebbe più largo');d=T.index('sua pietà')+9
    for i,(n,p) in enumerate(zip(N,[T[:a],T[b:c],T[d:]])): R.append(('174.%d'%i,n,p))
    return R
class K:
    def __init__(s,cnt=None): s.c=cnt or defaultdict(Counter)
    def cost(s,t,v):
        c=s.c.get(t); n=sum(c.values()) if c else 0; L=len(v)
        if len(t)==2: pri=0.0005*(0.12**L) if L else 0.00005
        else: pri=1e-6*(0.35**L) if L>=1 else 1e-9
        a=0.5
        return -math.log(((c[v] if c else 0)+a*pri*50)/(n+a*3))
def align(raw,P,key,free=False,beam=350,sk1=5.0,sk=9.0,gap=2.2):
    s='';p6=[];pv=False
    for ch in raw:
        if ch=='6': pv=True; continue
        s+=ch;p6.append(pv);pv=False
    n=len(s);m=len(P);INF=1e9
    B=[dict() for _ in range(n+1)]; B[0][0]=(0,None)
    memo={}
    def C(t,v):
        k=(t,v)
        if k not in memo: memo[k]=key.cost(t,v)
        return memo[k]
    for i in range(n+1):
        st=B[i]
        if st:
            for j in range(min(st),m):
                if j not in st: continue
                c=st[j][0]; g=0.3 if j and P[j]==P[j-1] else gap
                prev=st[j][1]
                if prev and prev[2]=='-' and g==gap: g=0.5 if free else 1.6
                if c+g<st.get(j+1,(INF,))[0]: st[j+1]=(c+g,(i,j,'-',''))
        if i==n: break
        it=sorted(st.items(),key=lambda x:x[1][0])[:beam]
        for j,(c,_) in it:
            def pu(ii,jj,cc,t,v):
                if cc<B[ii].get(jj,(INF,))[0]: B[ii][jj]=(cc,(i,j,t,v))
            pu(i+1,j,c+(sk1 if s[i]=='1' else sk),s[i]+'?','')
            if s[i]=='2' and p6[i] and P[j:j+3]=='men': pu(i+1,j+3,c+1.5,'62','men')
            if i+2<=n:
                t=s[i:i+2]
                if t[0]=='1': pu(i+2,j,c+2.0,t,'')
                else:
                    for L in range(0,5):
                        if j+L<=m: pu(i+2,j+L,c+3.6+C(t,P[j:j+L]),t,P[j:j+L])
            if i+3<=n and s[i]!='1':
                t=s[i:i+3]
                for L in range(1,19):
                    if j+L<=m: pu(i+3,j+L,c+3.6+C(t,P[j:j+L]),t,P[j:j+L])
    j=m if m in B[n] else max(B[n]); tot=B[n][j][0]; out=[]; i=n
    while B[i][j][1]:
        a,b,t,v=B[i][j][1]; out.append((t,v if t!='-' else P[b:j],b,a)); i,j=a,b
    return tot,out[::-1]
def show(out,E):
    r=[]
    for t,v,b,a in out:
        w='_' if (b+len(v)) in E and v else ''
        r.append('(-%s)%s'%(v,w) if t=='-' else '%s%s%s'%(t,'='+v if v else '·',w))
    return ' '.join(r)
def init():
    k=K(); V=json.load(open(MS+'/cle/KEY-SYSA-v2.json'))
    for t,v in V['values'].items():
        if v[0] and t not in('70','72','78'): k.c[t][v[0]]=8
    for t,v in V['nomen'].items(): k.c[t][v[0]]=3
    return k
if __name__=='__main__':
    R=pairs(); k=init()
    for it in range(int(sys.argv[1])):
        new=defaultdict(Counter); T=0; outs=[]
        for nme,c,p in R:
            P,E=nw(p); x,o=align(c,P,k,free=nme=='87'); T+=x; outs.append((nme,show(o,E)))
            for t,v,_,_ in o:
                if t[0]!='-' and '?' not in t: new[t][v]+=1
        k=K(new); print(it,round(T,1),file=sys.stderr)
    for a,b in outs: print('##',a);print(b)
    print('## KEY')
    for t in sorted(new,key=lambda t:(len(t),t)):
        if t[0]!='1': print(t,dict(new[t].most_common(6)))
