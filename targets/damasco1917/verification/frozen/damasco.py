# Clave "Damasco" (cat. 10815) : parsing, modèle de lettres espagnol (quadrigrammes), recherche de clé par escalade. Python pur.
# Usage : python3 -I damasco.py prep | run
import re,sys,json,math,random,unicodedata
HERE='/Users/bdudout/Documents/cypher/dechiffrements-europe/clave-damasco-10815/'
QUIJOTE='/Volumes/SPOF_2/Archives-Veille-cyber/deplaces-disque-interne-1611/_shared/cyphersolver/targets/esp318/lit/quijote.txt'
SEED_HOLD=20261217; N_WIT=200; RESTARTS=10; MIN_LETTERS=18
SYMS=list(range(10,37)); SI={s:i for i,s in enumerate(SYMS)}
FREQ_ORDER='eaosnridlctumpbghvqyfjzxkw'
def parse():
    t=open(HERE+'TRANSCRIPTION-PROFIL.md',encoding='utf-8').read()
    body=t.split('### Page 1')[1].split('## 2')[0]
    lines=[m.group(3) for m in re.finditer(r'^P([12])-(\d\d)\s+(.*)$',body,re.M)]
    s=' '.join(lines)
    s=re.sub(r'\[[^\]]*\]',' ',s)
    s=re.sub(r'\d?\?\?','XX',s)
    s=re.sub(r'(\d\??|XX)\s+(?=\d|XX)',lambda m:m.group(1)+'-',s)
    segs=[];nfl=0
    for m in re.finditer(r'(?:\d{2}\??|XX)(?:\s*-\s*(?:\d{2}\??|XX))*',s):
        parts=re.split(r'\s*-\s*',m.group(0)); cur=[]
        for p in parts:
            if p=='XX':
                if cur: segs.append(cur); cur=[]
            else:
                if p.endswith('?'): nfl+=1
                cur.append(int(p.rstrip('?')))
        if cur: segs.append(cur)
    return segs,nfl
def build_lm():
    t=open(QUIJOTE,encoding='utf-8',errors='ignore').read()
    a=t.find('*** START OF'); b=t.find('*** END OF')
    if a>=0 and b>a: t=t[a:b]
    t=unicodedata.normalize('NFD',t.lower())
    t=t.replace('ñ','n')
    x=[ord(c)-97 for c in t if 'a'<=c<='z']
    V=26; N=len(x)
    c=[[0]*(V**o) for o in range(5)]
    for i in range(N):
        c[1][x[i]]+=1
        if i>=1: c[2][x[i-1]*V+x[i]]+=1
        if i>=2: c[3][(x[i-2]*V+x[i-1])*V+x[i]]+=1
        if i>=3: c[4][((x[i-3]*V+x[i-2])*V+x[i-1])*V+x[i]]+=1
    prev=[(c[1][w]+1)/(N+V) for w in range(V)]
    for o in range(2,5):
        cur=[0.0]*(V**o); nctx=V**(o-1)
        for ctx in range(nctx):
            row=c[o][ctx*V:(ctx+1)*V]; tot=sum(row); ty=sum(1 for v in row if v>0)
            lam=tot/(tot+ty) if tot>0 else 0.0
            low=(ctx%(V**(o-2)))*V if o>2 else 0
            for w in range(V):
                ml=row[w]/tot if tot>0 else 0.0
                cur[ctx*V+w]=lam*ml+(1-lam)*prev[low+w]
        prev=cur
    return [math.log(p) for p in prev],N
def windows(segs):
    W=[]  # (a,b,c,d) en indices de symboles
    for sg in segs:
        idx=[SI[v] for v in sg]
        for j in range(3,len(idx)): W.append((idx[j-3],idx[j-2],idx[j-1],idx[j]))
    return W
def total(L,W,k):
    return sum(L[((k[a]*26+k[b])*26+k[c])*26+k[d]] for a,b,c,d in W)
def climb(L,segs,W,rng,randomize):
    cnt=[0]*27
    for sg in segs:
        for v in sg: cnt[SI[v]]+=1
    order=sorted(range(27),key=lambda i:-cnt[i]); letters=[ord(ch)-97 for ch in FREQ_ORDER]
    k=[0]*27
    for r,i in enumerate(order): k[i]=letters[r%26]
    if randomize:
        vals=[k[i] for i in order]; rng.shuffle(vals)
        for r,i in enumerate(order): k[i]=vals[r]
    aff=[[] for _ in range(27)]
    for wi,w in enumerate(W):
        for s in set(w): aff[s].append(wi)
    def part(ids,k): return sum(L[((k[W[i][0]]*26+k[W[i][1]])*26+k[W[i][2]])*26+k[W[i][3]]] for i in ids)
    used=[0]*26
    for i in range(27): used[k[i]]+=1
    best=total(L,W,k)
    if sum(1 for u in used if u)<MIN_LETTERS: pass
    improved=True
    while improved:
        improved=False
        for s in range(27):
            ids=aff[s]; base=part(ids,k); old=k[s]
            for l in range(26):
                if l==old: continue
                # contrainte : au moins MIN_LETTERS lettres distinctes
                nu=sum(1 for u in used if u)-(1 if used[old]==1 else 0)+(1 if used[l]==0 else 0)
                if nu<MIN_LETTERS: continue
                k[s]=l; sc=part(ids,k)
                if sc>base+1e-9:
                    best+=sc-base; base=sc; used[old]-=1; used[l]+=1; old=l; improved=True
                else: k[s]=old
        for i in range(27):
            for j in range(i+1,27):
                if k[i]==k[j]: continue
                ids=list(set(aff[i])|set(aff[j])); base=part(ids,k)
                k[i],k[j]=k[j],k[i]; sc=part(ids,k)
                if sc>base+1e-9: best+=sc-base; improved=True
                else: k[i],k[j]=k[j],k[i]
    return k,best
def search(L,segs,rng):
    W=windows(segs); bk,bs=None,-1e18
    for r in range(RESTARTS):
        k,s=climb(L,segs,W,rng,randomize=(r>0))
        if s>bs: bk,bs=k[:],s
    return bk,bs
def lp(L,segs,k):
    W=windows(segs); return total(L,W,k),len(W)
if __name__=='__main__':
    mode=sys.argv[1]; segs,nfl=parse()
    if mode=='prep':
        json.dump(segs,open(HERE+'segments.json','w'))
        print('segments',len(segs),'groupes',sum(map(len,segs)),'doutes(?) inclus',nfl,'longueurs',sorted(map(len,segs)))
    elif mode=='run':
        L,nq=build_lm(); print('corpus lettres',nq,flush=True)
        ids=list(range(len(segs))); rng=random.Random(SEED_HOLD); nh=round(len(ids)/3); held=sorted(rng.sample(ids,nh)); train=[i for i in ids if i not in held]
        T=[segs[i] for i in train]; H=[segs[i] for i in held]
        json.dump({'held':held,'train':train},open(HERE+'tirage.json','w'))
        print('train',len(T),'segments',sum(map(len,T)),'groupes ; held',len(H),'segments',sum(map(len,H)),'groupes',flush=True)
        key,sc=search(L,T,random.Random(1))
        a,n=lp(L,H,key); real=a/n; a2,n2=lp(L,T,key)
        print('REEL : train %.3f held %.3f (nats/fenetre ; n_held=%d fenetres)'%(a2/n2,real,n),flush=True)
        wit=[]
        for w in range(N_WIT):
            r=random.Random(1000+w); allv=[v for sg in T for v in sg]; r.shuffle(allv); Ts=[];i=0
            for sg in T: Ts.append(allv[i:i+len(sg)]); i+=len(sg)
            kw,_=search(L,Ts,r); a,n=lp(L,H,kw); wit.append(a/n)
            if w%20==19: print('temoins',w+1,'max',round(max(wit),3),flush=True)
        print('TEMOINS : max %.3f moyenne %.3f min %.3f ; >= reel : %d/200'%(max(wit),sum(wit)/len(wit),min(wit),sum(1 for x in wit if x>=real)))
        ok= real>=-3.2 and real>max(wit)+0.5
        print('RESULTAT:','SUCCES' if ok else 'ECHEC')
        json.dump({'key':{str(SYMS[i]):chr(97+key[i]) for i in range(27)},'real_held':real,'witnesses':wit,'ok':ok},open(HERE+'resultat-mesure.json','w'))
