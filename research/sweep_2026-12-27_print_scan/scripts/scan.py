# words in printed Latin/French/German catalogues and charter editions that only make sense after a medieval cipher is undone
import re,glob,unicodedata,sys,collections,itertools,os,json
sys.stdout.reconfigure(encoding='utf8')
def nm(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('ſ','s')) if not unicodedata.combining(c)).replace('j','i').replace('v','u')
DF=collections.Counter(); F=[f for f in glob.glob('tx/*.txt') if os.path.getsize(f)>20000]
txt={}
for f in F:
    t=open(f,encoding='utf8',errors='replace').read(); txt[f]=t; DF.update(set(re.findall('[a-z]{3,}',nm(t))))
N=len(F); print(N,'volumes',len(DF),'forms'); K=max(3,N//40)
A='abcdefghiklmnopqrstuxyz'
FW=dict(zip('bfkpx','aeiou')); BW=dict(zip('zdhnt','aeiou'))
def sub(w,M):
    P=[i for i,c in enumerate(w) if c in M]
    if not 2<=len(P)<=8: return
    n=sum(c in 'aeiou' for c in w)
    if n>len(P)-1 or n>2: return
    for r in range(len(P),max(1,len(P)-3),-1):
        for S in itertools.combinations(P,r):
            yield ''.join(M[c] if i in S else c for i,c in enumerate(w)),r
def cae(w,k): return ''.join(A[(A.index(c)+k)%23] if c in A else '?' for c in w)
out=[]
for f,t in txt.items():
    for m in re.finditer(r"[^\W\d_]{5,}",t):
        o=m.group(); w=nm(o)
        if not w.isascii() or DF[w]>max(1,K//2): continue
        H=[]
        for d,r in sub(w,FW) or (): 
            if DF[d]>=K: H.append(('vowel+1',d)); break
        for d,r in sub(w,BW) or ():
            if DF[d]>=K and r>=3: H.append(('vowel-1',d)); break
        if DF[w]<=1:
            for k in(1,-1,2,-2,3,-3):
                d=cae(w,k)
                if len(w)>=6 and '?' not in d and DF[d]>=K: H.append(('shift%+d'%k,d))
            if len(w)>=7 and DF[w[::-1]]>=3*K: H.append(('reversed',w[::-1]))
        for h in H: out.append((h[0],o,h[1],DF[h[1]],f[3:-4],re.sub(r'\s+',' ',t[max(0,m.start()-130):m.end()+130])))
C=collections.Counter(x[0] for x in out); print(C)
for x in sorted(out,key=lambda x:(x[0],x[4])): print('##',x[0],x[1],'=',x[2],x[3],'|',x[4],'|',x[5])
# scholars' remarks
P=re.compile(r"(litteris (?:arcanis|secretis|ignotis|occultis)|charactere? (?:arcan|occult|ignot)\w*|scriptura (?:secreta|arcana|occulta)|cryptograph\w*|cryptogram\w*|kryptogra\w*|geheimschrift\w*|en chiffres? (?:secr|non)\w*|écriture (?:secrète|chiffrée|cryptogr\w*)|caract[eè]res? (?:secrets|inconnus|cryptogr\w*)|notis (?:arcanis|secretis|ignotis)|secret writing|in cipher|in cypher|non intelleg\w*|scrittura (?:segreta|cifrata)|in cifra|caratteri (?:ignoti|segreti|occulti)|unentziffert|nicht entziffer\w*)",re.I)
with open('remarks.txt','w',encoding='utf8') as g:
    n=0
    for f,t in txt.items():
        for m in P.finditer(t): n+=1; g.write('@@ %s | %s\n'%(f[3:-4],re.sub(r'\s+',' ',t[max(0,m.start()-220):m.end()+260])))
print(n,'remarks')
