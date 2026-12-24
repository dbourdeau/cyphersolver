"""python ana2.py [TAG...]: strict offline detector; prints new pages only."""
from ana import cached,CIT,known,M,lm,re,json,os,sys
STR=re.compile(r"following (is the |is a copy of the )?(cipher|cryptogram|cypher)|cipher (is|was|reads|read) as follows|(cannot|could not|can ?not|unable to|been able to|failed to)( \w+){0,3} (decipher|translate|solve|interpret|make out|unravel)\w*|undecipher\w+|(solve|read|decipher) (the|this) (cryptogram|cipher)|(cipher|cryptogram)( \w+){0,6} (found|picked up)|(advertisement|personal)s?( \w+){0,5} (in )?(cipher|cypher|cryptogram)|(cipher|cypher)( \w+){0,2} (advertisement|personal)s?\b",re.I)
def clean(w):
    a=w.strip('.,;:!?"\'()-')
    return a if re.fullmatch(r'[A-Z]?[a-z]+|[A-Z]+',a) else None
def letters(t):
    T=[(m.group(),m.start(),m.end()) for m in re.finditer(r'\S+',t)]; C=[]
    for w,_,_ in T:
        a=clean(w); C.append(('x','') if a is None else ('s' if len(a)==1 else 'k' if known()[a.lower()]>=20 else 'u',a))
    i=0
    while i<len(C):
        if C[i][0] not in 'us': i+=1; continue
        j=i; good=i; miss=0
        while j<len(C) and miss<2:
            if C[j][0] in 'us': good=j; miss=0
            else: miss+=1
            j+=1
        seg=C[i:good+1]; U=[a for c,a in seg if c in 'us']; L=''.join(U).lower()
        if len(L)>=20 and len(U)>=0.7*len(seg):
            sc=M.per_char(lm.norm(L,'modern')); proper=sum(1 for a in U if len(a)>1 and a[0].isupper() and a[1:].islower())/len(U)
            if sc<-3.6 and proper<0.5: yield sc,T[i][1],T[good][2]
        i=good+1
    # one long unbroken string
    for m in re.finditer(r'\b([A-Z]{16,}|[a-z]{22,})\b',t):
        if M.per_char(m.group().lower())<-3.6: yield -9,m.start(),m.end()
if __name__=='__main__':
    seen=set(open('ana2_seen.txt').read().split()) if os.path.exists('ana2_seen.txt') else set()
    tags=set(sys.argv[1:]); n=k=0; new=[]
    for l in open('index.jsonl',encoding='utf8'):
        r=json.loads(l)
        if tags and r['tag'] not in tags or r['id'] in seen: continue
        seen.add(r['id']); new.append(r['id']); t=cached(r['alto']); n+=1
        cp=[m.start() for m in CIT.finditer(t)]; pp=[m.start() for m in re.finditer(r'PERSONAL|MATRIMONIAL|LOST AND FOUND',t)]
        near=lambda p,d=2500: any(abs(p-c)<d for c in cp)
        o=[]
        for sc,a,b in letters(t):
            if near(a) or r['tag'].startswith('H'): o.append(('L%.1f'%sc,a,b))
        for m in re.finditer(r'(?:\b\d{1,5}\b[ \n.,;:\-—]{1,3}){9,}',t):
            if near(m.start()) or r['tag'].startswith('H') and any(0<m.start()-c<6000 for c in pp): o.append(('N',m.start(),m.end()))
        last=-9999
        for m in STR.finditer(t):
            if near(m.start(),500) and m.start()-last>700: o.append(('S',m.start(),m.end())); last=m.start()
        if o:
            k+=len(o); print(f"## {r['id']} [{r['tag']}] {r['title'][:22]}")
            for kd,a,b in o[:9]:
                p,q=(130,200) if kd=='S' else (70,60)
                print('  ',kd,re.sub(r'\s+',' ',t[max(0,a-p):a]+'⟦'+t[a:min(b,a+260)]+'⟧'+t[b:b+q]))
    open('ana2_seen.txt','a').write('\n'.join(new)+'\n'); print(n,'pages',k,'hits')
