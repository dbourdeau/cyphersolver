"""Second held-out test: key.tsv, unchanged, on images 90-94 and 103-105.
usage: measure2.py KEY NUMBERS GLOSS [--train]      (standard library only)
NUMBERS: '[090L-01] 12 34~ {clear words} 5?6'      GLOSS: '[090L-01] words ^name [...] doubtful[?] | words'
The values (grades A and B) of the numbers of a half page must be found, in order and without overlap, in the clear
text of 1757 of the same half page, each on its own line, the line before or the line after. Best alignment by
dynamic programming. No manual judgement."""
import sys,os,re,random,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','fullsize','tools'))
from key import norm,alts,SEEN          # spelling rules and variants already published with the key, not changed
NAMES={'201','689','759','915','1070','1107','1118','1137','1147','1201','1244','1264','1284'}   # persons and places
GROUPS={'I (images 90-94)':('090','091','092','093','094'),'II (images 103-105)':('103','104','105')}
SEEDS=(1757,2412,90105); N=200
LAB=re.compile(r'\[(\d{3}[LR])-(\d+)\]\s*(.*)')

def readkey(p):
    k={}
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or l.startswith('number'): continue
        n,g,v=l.rstrip('\n').split('\t')[:3]
        if g not in 'AB': continue
        base=[norm(re.sub(r'\([^)]*\)','',re.sub(r' \(1030.*','',a))) for a in v.split(',')]
        forms=sorted(alts(v)|set(SEEN.get(n,[])),key=lambda s:(-len(s),s))
        k[n]=(tuple(forms),max(1,min(len(b) for b in base if b)),'(' in v,n in NAMES)
    return k
def readlines(p):
    d=collections.OrderedDict()
    for l in open(p,encoding='utf-8'):
        m=LAB.match(l.strip())
        if m: d[(m[1],int(m[2]))]=m[3]
    return d
def numbers(s):
    s=re.sub(r'\{[^{}]*\}|<[^<>]*>',' ',s)
    return [x.rstrip('~') for x in re.findall(r'[\d?]*\d[\d?]*~?',s)]
def words(s):
    """(normalised word, is a name); struck words and unread words are left out"""
    s=re.sub(r'<[^<>]*>',' ',s).replace('[...]',' ').replace('[?]','').replace('|',' ')
    out=[]
    for w in s.split():
        n=norm(w.replace('&','et'))
        if n and n!='none': out.append((n,w.startswith('^')))
    return out
def pages(num,glo):
    P=collections.OrderedDict()
    for k in sorted(set(num)|set(glo)): P.setdefault(k[0],[]).append(k)
    res=[]
    for h,ks in P.items():
        text='';W=[];span={}
        for k in ks:
            a=len(text)
            for w,nm in words(glo.get(k,'')): W.append((len(text),len(text)+len(w),nm,w)); text+=w
            span[k]=(a,len(text))
        T=[]
        for i,k in enumerate(ks):
            a=span[ks[max(0,i-1)]][0]; b=span[ks[min(len(ks)-1,i+1)]][1]
            for n in numbers(num.get(k,'')): T.append((n,a,b,k))
        res.append((h,text,W,T))
    return res
def align(page,key,unit=False):
    """best alignment; returns the list (token index, start, end) of matched values"""
    h,text,W,T=page; L=len(text); cur=[(0,None)]*(L+1)
    for i,(n,a,b,k) in enumerate(T):
        if n not in key: continue
        forms,w,op,nm=key[n]; add={}
        for f in forms:
            s=text.find(f,a,b)
            while s>=0:
                e=s+len(f); v=cur[s][0]+(1000 if unit else 1000*w)+len(f)
                if v>add.get(e,(0,))[0]: add[e]=(v,(i,s,e,cur[s][1]))
                s=text.find(f,s+1,b)
        if add:
            best=(0,None); new=cur[:]
            for j in range(min(add),L+1):
                if j in add and add[j][0]>best[0]: best=add[j]
                if best[0]>new[j][0]: new[j]=best
                elif j>max(add) : break
            cur=new
    out=[];c=max(cur,key=lambda x:x[0])[1]
    while c: out.append(c[:3]); c=c[3]
    return out[::-1]
def score(PG,key):
    r=collections.Counter()
    for pg in PG:
        h,text,W,T=pg; cov=bytearray(len(text)); A=align(pg,key); hit={x[0] for x in A}
        for i,(n,a,b,k) in enumerate(T):
            r['numbers']+=1
            if a==b: r['no clear text near']+=1; continue
            if n not in key: continue
            f,w,op,nm=key[n]; r['val']+=1; r['let']+=w; r['val_nn']+=not nm
            if i in hit: r['valok']+=1; r['letok']+=w; r['val_nnok']+=not nm
        opn=bytearray(len(text))
        for i,s,e in A:
            cov[s:e]=opn[s:e]=b'\1'*(e-s)
            if key[T[i][0]][2]:
                for a,b,nm,w in W:
                    if a<=e-1<b and b-e<=3: opn[e:b]=b'\1'*(b-e)
        for a,b,nm,w in W:
            r['w']+=1; r['w_nn']+=not nm; r['wok']+=all(cov[a:b]); r['w_nnok']+=(not nm and all(cov[a:b]))
            r['wo']+=all(opn[a:b]); r['wo_nn']+=(not nm and all(opn[a:b]))
    return r
q=lambda a,b:a/b if b else 0
def rates(r): return {'letters':q(r['letok'],r['let']),'values':q(r['valok'],r['val']),'values, names left out':q(r['val_nnok'],r['val_nn']),'words':q(r['wok'],r['w']),'words, names left out':q(r['w_nnok'],r['w_nn'])}
def report(title,PG,key):
    r=score(PG,key); R=rates(r); print('==',title)
    print('numbers',r['numbers'],'; with no clear text near (left out)',r['no clear text near'],'; with a value A or B',r['val'],'= %.3f'%q(r['val'],r['numbers']-r['no clear text near']))
    for a,b,c in (('letters','letok','let'),('values','valok','val'),('values, names left out','val_nnok','val_nn'),('words','wok','w'),('words, names left out','w_nnok','w_nn')):
        print('  %-24s %d of %d = %.3f'%(a,r[b],r[c],R[a]))
    print('  words, open endings allowed: %d of %d = %.3f ; names left out %d of %d = %.3f'%(r['wo'],r['w'],q(r['wo'],r['w']),r['wo_nn'],r['w_nn'],q(r['wo_nn'],r['w_nn'])))
    ks=sorted(key,key=int); top=collections.Counter(); al=[]
    for seed in SEEDS:
        rnd=random.Random(seed); M=collections.defaultdict(list)
        for _ in range(N):
            v=[key[x] for x in ks]; rnd.shuffle(v)
            for a,b in rates(score(PG,dict(zip(ks,v)))).items(): M[a].append(b)
        al+=M['letters']
        print('  seed',seed,N,'shuffled keys:',' ; '.join('%s mean %.3f max %.3f'%(a,sum(M[a])/N,max(M[a])) for a in ('letters','values','words')))
    best=max(al); ok=R['letters']>=.85 and R['letters']>=best+.30
    print('  best shuffled key, letters: %.3f ; shuffled keys at or above the real key: %d of %d'%(best,sum(x>=R['letters'] for x in al),len(al)))
    print('  VERDICT:','TOO SHORT' if r['val']<60 else 'PASS' if ok else 'FAIL'); return r
def main(kf,nf,gf,train=False):
    key=readkey(kf); PG=pages(readlines(nf),readlines(gf)); print('key: values A and B',len(key))
    if train: report('training pages (the key was cut from them: not a test)',PG,key); return
    report('ALL',PG,key)
    for g,v in GROUPS.items(): report(g,[p for p in PG if p[0][:3] in v],key)
    print('== per half page, no verdict: letters, values')
    for p in PG:
        r=score([p],key); print('  %s letters %d/%d values %d/%d numbers %d words %d/%d'%(p[0],r['letok'],r['let'],r['valok'],r['val'],r['numbers'],r['wok'],r['w']))
if __name__=='__main__': main(*sys.argv[1:4],train='--train' in sys.argv)
