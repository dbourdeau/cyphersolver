"""Cipher words of three letters or more found, letter for letter, at the expected place of the clear resolution.
The place (window of 80 letters either side) is fixed only by the words that both copies have in clear, so it does not depend on the key.
u=v, i=j=y, c=k. Controls: 200 keys with the letters shuffled inside each alphabet (seed 3932), and all numbers shifted by one."""
import re,sys,random,json,pathlib
from difflib import SequenceMatcher
H=pathlib.Path(__file__).resolve().parent; T0=H.parent
sys.path.insert(0,str(T0)); from decode import key,items,words
M=80
def norm(s):
    s=s.lower().replace('ij','i').translate(str.maketrans('vjyk','uiic'))
    return re.sub(r'[^a-z]','',s)
def clear(f):
    t=''
    for l in open(H/f):
        if '\t' in l: t+=' '+re.sub(r'[-„=]\s*$','~',l.rstrip('\n').split('\t',1)[1])
    t=re.sub(r'~\s*','',t); t=re.sub(r'</?(del|ins|marg)>',' ',t)
    return [w for w in (norm(x) for x in t.split()) if w]
def anchors(ws,cl):
    "position in the clear copy of the words left in clear in the cipher letter"
    seq=[];own=[]
    for i,w in enumerate(ws):
        if w['type']=='t':
            for x in w['s'].split():
                x=norm(x)
                if x: seq.append(x);own.append(i)
    mp={}
    for a,b,n in SequenceMatcher(None,seq,cl,autojunk=False).get_matching_blocks():
        if n>=2 or (n==1 and len(seq[a])>=7):
            for j in range(n): mp[own[a+j]]=b+j
    return mp
def score(ws,cl,mp,off,full):
    n=ok=0;miss=[]
    ks=sorted(mp)
    import bisect
    for i,w in enumerate(ws):
        if w['type']!='w' or len(w['nums'])<3: continue
        j=bisect.bisect(ks,i); lo=off[mp[ks[j-1]]] if j else 0; hi=off[mp[ks[j]]] if j<len(ks) else len(full)
        win=full[max(0,lo-M):hi+M]; n+=1
        s=norm(w['s']) if '#' not in w['s'] else '#'
        if s in win: ok+=1
        else: miss.append((w['line'],w['s']))
    return ok,n,miss
T,C=key(T0/'key.tsv'); it=items(T0/'transcription.txt'); out={}
for f in ('clear_C.txt','clear_D.txt'):
    cl=clear(f); off=[0]
    for x in cl: off.append(off[-1]+len(x))
    full=''.join(cl); ws=words(it,T,C); mp=anchors(ws,cl)
    ok,n,miss=score(ws,cl,mp,off,full); rnd=random.Random(3932); r=[]
    for _ in range(200):
        TT={}
        for a,t in T.items():
            v=list(t.values()); rnd.shuffle(v); TT[a]=dict(zip(t,v))
        r.append(score(words(it,TT,C),cl,mp,off,full)[0])
    sh={}
    for d in (1,-1):
        TT={a:{str(int(k)+d):v for k,v in t.items()} for a,t in T.items()}
        sh[d]=score(words(it,TT,C),cl,mp,off,full)[0]
    out[f]=dict(found=ok,total=n,anchors=len(mp),shuffled_mean=sum(r)/200,shuffled_max=max(r),shift=sh,missing=miss)
    print(f,ok,n,round(ok/n,4),'anchors',len(mp),'shuffled mean',sum(r)/200,'max',max(r),'shifted',sh)
    print(' ; '.join(a+' '+b for a,b in miss))
json.dump(out,open(H/'check.json','w'),indent=1,ensure_ascii=False)
