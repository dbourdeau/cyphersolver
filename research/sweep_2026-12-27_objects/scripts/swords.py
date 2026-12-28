"""Sword-blade letter strings, about 1100-1350: corpus and tests (27 Dec 2026).
Only strings of 9 letters or more that no editor reads as plain words. Letters as printed, brackets dropped;
Wagner et al. 2009 (W09) where they re-read the blade, else Drboglav 1984 (D + table.number), Wegeli 1904 (Weg.), and others.
usage: python -X utf8 swords.py <vulgate.txt> <german.txt>"""
import re,sys,math,random,collections,unicodedata
S={
'Fyris 74':('SCSDXCEROXMATRCIIISSCSDXCERNISSCSDXMTOERISC','W09 p.30'),
'Karlstad':('ERTISSDXCNERTISSDX','W09 p.24'),
'Berlin W 897':('NREHRISSDXCIC/NEHRISSDXCNERISS','W09 p.33'),
'Berlin W 879':('NEHDXOEHRNISSDX/NRISSDVIX','W09 p.33'),
'Marburg':('NEHDXOEHRNISSDXOEHRNISS','W09 p.33'),
'Berlin W 1830':('SCSMAOAUTERRINIUS/CEIINISROXMTINIUSRN','W09 p.30'),
'St Omer 568':('NEDRINFISSDRNFISCCDXMAISSDRIFISSDRIN/NEDRIATNGDRINFISRCCDRINCDRINFISSDRINEN','W09 fn 80'),
'Oldenburg (Altenesch)':('NEDRCNEDRUSDRCNEDRUI','W09 fn 82'),
'Witham':('NDXOXCHWDNCHDXORVI','targets/witham1250'),
'Alphen':('BENEDOXOFTISSCSDRRISCDICECMTINIUSCSDNI/DIOXMTINIUSESDIOMTINIUSCSDICCCMTDICIIZISI','targets/alphen1200'),
'St Omer 2486':('NEDEHEREMEDENI','Weg. p.264'),
'Gottlieben':('NEDROEDOIBCDID','Weg. fig.33'),
'Sakrow-Paretz':('NNSDICNRCAESDICNESDICNNDIEDIE/NESDICNNNESDICOSNSDIGSNCNNLACN','Weg. fig.35'),
'Lauske':('DICNACNSN/NAGNDIGOE','Weg. fig.36'),
'Berlin AD 7370':('NNDICOTACNNSDIEMD/MNSDICVANNNSG','Weg. fig.37'),
'Jeetzel':('RCANSDICANS','Weg. fig.39'),
'Stettin':('DICNLACDICNLA/DICNLACDICLAE','Weg. figs 40-41'),
'Rouen':('NPATERFNFIDICATVIS','Weg. fig.42'),
'Haus Offer':('NSDICOLTNNSDIC','Weg. fig.43'),
'Helsinki, Weg. 47':('SHEXFRHEXFRHEXFRS','Weg. fig.47'),
'Izyaslavl':('SNEXPNEXPNEXPNS','D III.9'),
'Kherson':('SNERENERENERENERENERES','D III.10'),
'Finland, D III.11':('NERENERENERENERENERENERE','D III.11'),
'Finland, D VI.9':('VRNETUDNELVREXETVNEV','D VI.9'),
'Passeln, D VI.1':('SNESNDUONMINIODIFS','D VI.1'),
'Passeln, D VI.2':('NISHIECGESRUAX/IVSXSHEREAOAH','D VI.2'),
'Lithuania, Utena':('NRCXOXONEAORNININI','D VI.10'),
'England, Oakeshott pl.6B':('NEDASEDNGREDA','D VII.4'),
'Neubrandenburg':('SCSTNNDENCDTAORRNCDTNNEDN/NCDTICDI','D VII.7'),
'Makaretska Dacha':('SNEDNOENEDXIVUMEDNOERUCOES/SNEMACPUNEDERUEOHEDACPUNES','D VII.8'),
'Lithuania, D VIII.3':('HERENAOHRSHDERTN','D VIII.3'),
'France, Gay':('NREDAREDX/NNADNNADNNADNNADNNADN','D VIII.2'),
'Post 1918 fig.4':('NERSUHSUDHNSUXSDNDU','D VIII.6'),
'Riga V8433':('NREIVRDIRXREDIOIOISIAUNDI/NMRHRIOIIVGREOIIVVANDHE','D VIII.7'),
'Poland, Glosek 60':('NRCDISECNRCDISIGERCDISIGNRCDISN/NRCDISICENSNRCNNRCDISDVERCDISIA','D VIII.8'),
'Latvia, D VIII.11':('NRMAONDENAMINRIAGIN','D VIII.11'),
'GDR, G.-K. 10':('RGANSDIGANSDIGANSDIGANI','D IX.3'),
'GDR, G.-K. 9':('DIGOHNSDIGVLCO/HNSDIGOHNSDIGANO','D IX.4'),
'GDR, G.-K. 19':('AENSDNONENSDIGNOUAENSDNOENONDUAEDISNNEUAE','D IX.5'),
'Passeln, D IX.8':('NIGODYGNUDICOLVGNUDICODI','D IX.8'),
'Near Leszno, G.-K. 11':('NRUDICNUDI/NUAGNNDICL','D IX.11'),
'Latvia, D IX.13':('DIOAGSDICNIEROHDI','D IX.13'),
'Latvia, D II.19':('GOXOAIEAIGOXOAMGVAINEXI','D II.19'),
'Pernik':('IHININIHVILPIDHINIHVILPN','sch'),
}
A='abcdefghiklmnopqrstuxyz'
def nrm(t,sp=False):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    t=t.replace('j','i').replace('v','u').replace('w','u'); return re.sub('[^a-z]+',' ' if sp else '',t)
def faces():
    for k,(s,_) in S.items():
        for f in s.split('/'): yield k,nrm(f)
if __name__=='__main__':
    F=list(faces()); L=[f for _,f in F]; n=sum(map(len,L))
    print(len(S),'blades',len(F),'faces',n,'letters; vowels %.2f'%(sum(c in 'aeiou' for f in L for c in f)/n))
    cnt=collections.Counter(''.join(L)); print(' '.join('%s%.3f'%(a,c/n) for a,c in cnt.most_common()))
    la=nrm(open(sys.argv[1],encoding='utf8',errors='replace').read(),1); de=nrm(open(sys.argv[2],encoding='utf8',errors='replace').read(8000000),1)
    src={'Latin text':la.replace(' ',''),'Latin initials':''.join(w[0] for w in la.split()),'German text':de.replace(' ',''),'German initials':''.join(w[0] for w in de.split())}
    G={}
    for nme,t in src.items():
        u=collections.Counter(t); N=len(t); b=collections.Counter(zip(t,t[1:]))
        G[nme]=(u,N,b)
        ll=sum(math.log((u[c]+1)/(N+26)) for f in L for c in f)/n
        # expected value of the statistic for text drawn from the model itself = minus entropy
        H=sum((u[c]/N)*math.log((u[c]+1)/(N+26)) for c in u)
        print('%-16s mean log p %.3f (its own text %.3f), shortfall %.3f'%(nme,ll,H,H-ll))
    random.seed(3)
    # letter-order test. Repeated blocks inside a blade are what make order; score each distinct pair of a blade once
    def sc(X,g):
        u,N,b=g; s=k=0
        for f in X:
            for a,c in set(zip(f,f[1:])):
                s+=math.log((b[(a,c)]+.5)/(N+300))-math.log((u[a]+1)*(u[c]+1)/N/N); k+=1
        return s/k
    M=1000
    for nme,g in G.items():
        o=sc(L,g); r=sc([f[::-1] for f in L],g); c=[]
        for _ in range(M):
            X=[]
            for f in L: q=list(f); random.shuffle(q); X.append(''.join(q))
            c.append(sc(X,g))
        print('%-16s order: score %.3f, shuffled mean %.3f, p forwards %.3f, p backwards %.3f'%(nme,o,sum(c)/M,(1+sum(x>=o for x in c))/(M+1),(1+sum(x>=r for x in c))/(M+1)))
    # repetition inside a face: share of letters covered by a block of 4+ that recurs in the same face
    def cov(f):
        m=[0]*len(f)
        for i in range(len(f)-3):
            if f.count(f[i:i+4])>1 or f.find(f[i:i+4],i+1)>=0 or f.find(f[i:i+4])<i:
                for j in range(i,i+4): m[j]=1
        return sum(m)
    o=sum(map(cov,L)); c=[]
    for _ in range(300):
        c.append(sum(cov(''.join(random.sample(f,len(f)))) for f in L))
    print('letters in 4-letter blocks repeated on the same face: %d of %d (%.0f%%), shuffled mean %.0f, max %d'%(o,n,100*o/n,sum(c)/300,max(c)))
    # blocks shared by different blades
    d=collections.defaultdict(set)
    for k,f in F:
        for i in range(len(f)-3): d[f[i:i+4]].add(k)
    print('4-letter blocks on most blades:',sorted(((len(v),k) for k,v in d.items()),reverse=True)[:14])
    # what real samples of each kind would score, same face lengths
    for nme,g in G.items():
        t=src[nme]; v=[]
        for _ in range(200):
            X=[]
            for f in L: i=random.randrange(len(t)-60); X.append(t[i:i+len(f)])
            v.append(sc(X,g))
        v.sort(); print('%-16s genuine samples score %.3f (95%% %.3f to %.3f); blades %.3f'%(nme,sum(v)/200,v[5],v[194],sc(L,g)))
    # one face per cluster of blades that share any 4-letter block, so that copies do not count twice
    par={k:k for k,_ in F}
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    for v in d.values():
        v=sorted(v)
        for w in v[1:]: par[find(w)]=find(v[0])
    cl=collections.defaultdict(list)
    for k,f in F: cl[find(k)].append(f)
    print('clusters',len(cl),'largest',max(map(len,cl.values())))
    for nme in ('Latin text','Latin initials','German text','German initials'):
        g=G[nme]; pf=[];
        for rep in range(20):
            L1=[random.choice(v) for v in cl.values()]; o=sc(L1,g); c=0
            for _ in range(200):
                c+=sc([''.join(random.sample(f,len(f))) for f in L1],g)>=o
            pf.append((1+c)/201)
        pf.sort(); print('%-16s one face per cluster: median p %.3f (range %.3f to %.3f)'%(nme,pf[10],pf[0],pf[-1]))
