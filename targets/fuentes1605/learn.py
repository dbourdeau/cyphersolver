"""Learn the group -> letters table from the learning letters (V6, V7, V8), by monotone alignment (Viterbi EM).
Usage: python3 learn.py  -> key_auto.tsv, align.txt"""
import re,math,collections,sys
T='transcriptions/'
def norm(s):
    s=s.lower().replace('ç','z').replace('ñ','n').replace('...','*')
    s=s.replace('v','u').replace('y','i').replace('j','i').replace('ss','s')
    return re.sub(r'[^a-z0-9*]','',s)
def cipher(n):
    paras=[];cur=[]
    for l in open(T+n+'_cipher.txt'):
        t=[x for x in l.split() if x not in('/','?') and not x.endswith('^')]
        cur+=t
        pass
    if cur: paras.append(cur)
    return paras
def clear(n): return [norm(l) for l in open(T+n+'_clear.txt') if l.strip()]
SEED={'26':'de','81':'lo','97':'s','84':'la','q':'n','V':'e','E':'e','99':'i','51':'co','311':'r','f':'r','2':'se','101':'que','501':'que','502':'que','303':'a','90_':'a','90':'e','94':'l','r':'o','3':'si','m':'i','28':'do','18':'mi','54':'ca','1':'sa','73':'re','74':'ra','66':'po','289':'s','9':'te','7':'to','25':'da','sas':'reidefrancia','dir':'francia','237':'para'}
V='aeiou'
def shape(s):
    if s=='' : return -5.0
    if len(s)==1: return -1.5
    if len(s)==2: return -2.0 if (s[1] in V) else (-2.6 if s[0] in V else -5)
    if len(s)==3: return -3.6 if (s in('que',) or (s[2] in V and s[0] not in V)) else -5.0
    return -4.5-0.35*len(s)
def maxl(t): return 13 if (t.rstrip('_~^#').isdigit() and int(t.rstrip('_~^#'))>=100) or len(t.rstrip('_~^#'))>=3 or t in('B','T','X','H','V','I','x','f') or t[-1] in '_#' else 4
def train(pairs,iters=14,verbose=False):
    cnt=collections.defaultdict(collections.Counter)
    for t,v in SEED.items(): cnt[t][v]+=8
    for it in range(iters):
        new=collections.defaultdict(collections.Counter); al=[]
        def lp(t,s):
            c=cnt.get(t); n=sum(c.values()) if c else 0
            pr=math.exp(shape(s))
            a=1.5
            return math.log(((c[s] if c else 0)+a*pr*0.25)/(n+a))
        for toks,txt in pairs:
            n,m=len(toks),len(txt); INF=-1e18
            band=max(60,int(m*0.12))
            best=[None]*(n+1); bp=[None]*(n+1)
            best[0]={0:0.0}; bp[0]={0:None}
            for i in range(n+1):
                row=best[i]
                # skip clear letters
                lo,hi=int(i*m/n)-band,int(i*m/n)+band
                for j in range(max(0,lo),min(m,hi)+1):
                    if j in row and j+1<=m:
                        c=-0.3 if txt[j]=='*' else -5.0
                        if row[j]+c>row.get(j+1,INF): row[j+1]=row[j]+c; bp[i][j+1]=(i,j,None)
                if i==n: break
                nx={};nb={}
                t=toks[i];L=maxl(t);cache={}
                for j,sc in row.items():
                    if j<lo or j>hi: continue
                    for k in range(0,L+1):
                        if j+k>m: break
                        s=txt[j:j+k]
                        if '*' in s: break
                        if s not in cache: cache[s]=max(lp(t,s),-9.5 if k<=1 else -99)
                        v=sc+cache[s]
                        if v>nx.get(j+k,INF): nx[j+k]=v;nb[j+k]=(i,j,s)
                best[i+1]=nx;bp[i+1]=nb
            # trace
            i,j=n,m; path=[]
            if j not in best[n]: j=max(best[n])
            while bp[i][j] is not None:
                pi,pj,s=bp[i][j]
                path.append((toks[pi] if s is not None else '--', s if s is not None else '('+txt[pj]+')'))
                i,j=pi,pj
            path.reverse(); al.append(path)
            for t,s in path:
                if t!='--': new[t][s]+=1
        cnt=new
        if it<4:
            for t,v in SEED.items(): cnt[t][v]+=2
    return cnt,al
def pairs(ls):
    P=[]
    for n in ls:
        c,p=cipher(n),clear(n)
        if len(c)==len(p): P+=list(zip(c,p))
        else: P.append((sum(c,[]),''.join(p)))
    return P
if __name__=='__main__':
    cnt,al=train(pairs(sys.argv[1:]))
    with open('align.txt','w') as f:
        for a in al:
            for i in range(0,len(a),18): f.write(' '.join(f'{t}={s}' for t,s in a[i:i+18])+'\n')
            f.write('\n')
    with open('key_auto.tsv','w') as f:
        for t in sorted(cnt,key=lambda t:-sum(cnt[t].values())):
            c=cnt[t]; f.write(f"{t}\t{sum(c.values())}\t"+' '.join(f'{s or "0"}:{k}' for s,k in c.most_common(5))+'\n')
