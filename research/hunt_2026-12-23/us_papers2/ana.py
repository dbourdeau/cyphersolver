"""python ana.py TAG... : offline. Prints cipher-like stretches from cached texts."""
from lib import *
from locfetch import cpath
from lang import lm
M=lm.load('en-modern',order=4,spaces=False)
def cached(alto):
    p=cpath(alto+'&full_text=1')
    if not os.path.exists(p): return ''
    d=json.loads(open(p,'rb').read()); return '\n'.join((v.get('full_text') or '') if isinstance(v,dict) else str(v) for v in d.values())
CIT=re.compile(r'c[iy]ph[eo]r|cryptogra',re.I)
def scan(t,near):
    T=[(m.group(),m.start()) for m in re.finditer(r'\S+',t)]
    res=[]
    # letters
    def cls(w):
        a=re.sub(r"[^A-Za-z]",'',w)
        if len(a)<2 or len(a)<0.75*len(w.strip('.,;:"\'-?!')): 
            return ('s',a) if len(re.sub(r'[.,;:]','',w))==1 and a else ('x',a)
        return ('k' if known()[a.lower()]>=3 else 'u',a)
    C=[cls(w) for w,_ in T]; i=0
    while i<len(C):
        if C[i][0] not in 'us': i+=1; continue
        j=i; miss=0; good=i
        while j<len(C) and miss<2:
            if C[j][0] in 'us': miss=0; good=j
            else: miss+=1
            j+=1
        seg=C[i:good+1]; L=''.join(a for c,a in seg if c in 'us').lower()
        if len(L)>=24 and sum(c in 'us' for c,_ in seg)>=0.75*len(seg):
            sc=M.per_char(lm.norm(L,'modern')); 
            a=max(0,i-14); b=good+15
            ctxk=sum(C[k][0]=='k' for k in list(range(a,i))+list(range(good+1,min(b,len(C)))))/max(1,(i-a)+min(b,len(C))-good-1)
            if sc<-3.8 and ctxk>=0.5: res.append((sc,ctxk,T[i][1],T[good][1]+len(T[good][0]),'L'))
        i=max(good,i)+1
    # numbers
    for m in re.finditer(r'(?:\b\d{1,5}\b[\s.,;:\-—]*){10,}',t):
        if near(m.start()): res.append((0,0,m.start(),m.end(),'N'))
    return res
if __name__=='__main__':
    tags=set(sys.argv[1:]); done=set()
    for l in open('index.jsonl',encoding='utf8'):
        r=json.loads(l)
        if tags and r['tag'] not in tags or r['id'] in done: continue
        done.add(r['id']); t=cached(r['alto'])
        cp=[m.start() for m in CIT.finditer(t)]; pp=[m.start() for m in re.finditer(r'PERSONAL|MATRIMONIAL|LOST AND FOUND',t)]
        near=lambda p: any(abs(p-c)<2000 for c in cp) or any(0<p-c<5000 for c in pp)
        for sc,ck,a,b,k in scan(t,near):
            print(f"## {r['id']} [{r['tag']}] {r['date']} {k} {sc:.2f} {ck:.2f}{' NEARCIPHER' if any(abs(a-c)<2500 for c in cp) else ''}\n   {t[max(0,a-90):a]!r} >>> {t[a:b][:400]!r} <<< {t[b:b+60]!r}")
    print(len(done),'pages')
