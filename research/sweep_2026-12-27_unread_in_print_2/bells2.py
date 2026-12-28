# Second test: letters checked by the editors of Deutsche Inschriften 39 (5 bells) + 5 bells read from the page image of Liebeskind 1905.
# '.' = unreadable. Control = letters shuffled inside each bell. Letter-pair score = mean pointwise mutual information.
import re,sys,math,random,collections,unicodedata
DI={'Ammerbach':'RFMFEVFLESLORPART','Grosskroebitz':'PRHEMDSPARNFSABHMELN','Lehesten':'DESAVIDANPDVORMAEGMENDAAN','Ossmaritz':'ABPDRRBEHSLHELHM.ANE','Ziegenhain':'LDNHRMRNSVMPIBHDEENSB'}
LI={'Graitschen':'PRBSLDEMASLRDRSDPNACFHNLHRHIMB','Sulzbach':'BFMRSHPLNFDSRAMPDENDEARH','Rodigast':'AMVENGPIHDERSBBRDS','Vogelgesang':'AEVRHEMSHRNDLNDINEISPM','Gauern':'ESVMMDERMDEBNVSPIR'}
G='C:/Users/dbour/cypher/lang/corpora/de-dta-1470-1610.txt'; LA='la/la-vulgate.txt'
def nrm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c)); return re.sub('[^a-z]+','',t.replace('j','i').replace('v','u').replace('w','u'))
def tab(f):
    t=nrm(open(f,encoding='utf8',errors='replace').read(6000000)); b=collections.Counter(zip(t,t[1:])); u=collections.Counter(t); n=len(t); A='abcdefghijklmnopqrstuvwxyz'
    return {(a,c):math.log((b[(a,c)]+.5)/(n+300))-math.log((u[a]+1)*(u[c]+1)/n/n) for a in A for c in A}
T={'German':tab(G),'Latin':tab(LA)}
def sc(L,g,circ):
    s=k=0
    for v in L:
        for i in range(len(v) if circ else len(v)-1):
            a,b=v[i],v[(i+1)%len(v)]
            if a=='.' or b=='.': continue
            s+=g[(a,b)];k+=1
    return s/k
def shuf(L):
    o=[]
    for v in L: q=list(v); random.shuffle(q); o.append(''.join(q))
    return o
V={'editors/base':{}, 'L->T':{'l':'t'}, 'H->U':{'h':'u'}, 'F->H':{'f':'h'}, 'D->C':{'d':'c'}, 'T->G':{'t':'g'}, 'L->T,H->U,F->H':{'l':'t','h':'u','f':'h'}}
def lo(S,m): 
    return [''.join(m.get(c,c) for c in v.lower().replace('v','u')) for v in S.values()]
N=2000; random.seed(5)
if __name__=='__main__':
    print('letters',sum(len(v.replace('.','')) for v in {**DI,**LI}.values()))
    for gn,grp in (('all 10',{**DI,**LI}),('editors 5',DI),('Liebeskind 5',LI)):
        for vn,m in V.items():
            if gn!='all 10' and vn!='editors/base': continue
            L=lo(grp,m); S=[shuf(L) for _ in range(N)]; r=[]
            for tn,g in T.items():
                for circ in (0,1):
                    c=[sc(x,g,circ) for x in S]; o=sc(L,g,circ); b=sc([v[::-1] for v in L],g,circ)
                    r.append('%s %s fwd p=%.3f back p=%.3f'%(tn,'round' if circ else 'line',sum(x>=o for x in c)/N,sum(x>=b for x in c)/N))
            print(gn,'|',vn,'|',' ; '.join(r),flush=True)
