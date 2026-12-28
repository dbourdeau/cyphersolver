"""Rune trigram model from K-samsoek (srdb) XML pages, and simple-system tests with a random control.
usage: python -I runelm.py <dir with rNNNNN.xml> [N352|LOVSUND|NARSAQ|THAMES ...]"""
import re,sys,glob,os,math,random,itertools,html
sys.stdout.reconfigure(encoding='utf8')
from collections import Counter
FU='fuþorkhniastbmlR'          # 16-rune futhark
def load(d):
    out=[]
    for f in sorted(glob.glob(os.path.join(d,'r*.xml'))):
        t=open(f,encoding='utf8',errors='replace').read()
        for rec in t.split('<record>')[1:]:
            sig=re.search(r'<soch:number>([^<]+)</soch:number>\s*<soch:type xml:lang="sv">Signum</soch:type>',rec)
            tr=re.search(r'Translitterering P</soch:type>.*?<soch:text[^>]*>([^<]*)</soch:text>',rec,re.S)
            if tr: out.append((sig.group(1) if sig else '?',html.unescape(tr.group(1))))
    return out
M={'A':'a','á':'a','ą':'o','æ':'a','ø':'o','å':'o','e':'i','y':'u','d':'t','g':'k','p':'b','ð':'þ','v':'u','c':'s','z':'s','q':'k','w':'u','x':'s','n':'n'}
def norm(s):
    s=re.sub(r'§\w','',s); s=re.sub(r'[()\[\]]','',s)
    r=''
    for ch in s:
        if ch in FU: r+=ch
        elif ch in 'ʀ': r+='R'
        elif ch in M: r+=M[ch]
        elif ch in '-…?*': r+='.'
        # dividers and spaces dropped
    return r
class LM:
    def __init__(s,recs):
        s.c3=Counter(); s.c2=Counter(); s.c1=Counter(); s.n=0
        for _,t in recs:
            for part in norm(t).split('.'):
                if len(part)<4: continue
                p='^^'+part
                for i in range(2,len(p)): s.c3[p[i-2:i+1]]+=1; s.c2[p[i-2:i]]+=1
                for a in part: s.c1[a]+=1; s.n+=1
        s.b2=Counter(); s.b1=Counter()
        for g,c in s.c3.items(): s.b2[g[1:]]+=c; s.b1[g[1]]+=c
    def score(s,x):
        x=x.replace('.',''); p='^^'+x; t=0
        for i in range(2,len(p)):
            u=(s.c1[p[i]]+.5)/(s.n+8); b=(s.b2[p[i-1:i+1]]+5*u)/(s.b1[p[i-1]]+5); q=(s.c3[p[i-2:i+1]]+5*b)/(s.c2[p[i-2:i]]+5)
            t+=math.log(q)
        return t/max(1,len(x))
def subst_battery(x):
    """all simple systems on a plain runic string -> [(name,text)], for both rune orders (...tbmlR and ...tblmR)"""
    o=[]
    for on,F in (('ml',FU),('lm',FU.replace('ml','lm'))):
        for nm,y in (('fwd',x),('rev',x[::-1])):
            for k in range(1,16): o.append((f'{on} {nm} shift{k}',''.join(F[(F.index(c)+k)%16] for c in y)))
            o.append((f'{on} {nm} atbash',''.join(F[15-F.index(c)] for c in y)))
            aett=[F[:6],F[6:11],F[11:]]
            for p in list(itertools.permutations(range(3)))[1:]:
                m={}
                for i in range(3):
                    for j,c in enumerate(aett[i]):
                        a=aett[p[i]]; m[c]=a[j] if j<len(a) else '.'
                o.append((f'{on} {nm} aett{p}',''.join(m[c] for c in y)))
    for nm,y in (('fwd',x),('rev',x[::-1])):
        o.append((nm+' plain',y))
        for w in range(2,7):           # columnar reading and its inverse
            o.append((f'{nm} col{w}',''.join(y[i::w] for i in range(w))))
            n=len(y); idx=[j for i in range(w) for j in range(i,n,w)]; r=['']*n
            for a,b in zip(idx,y): r[a]=b
            o.append((f'{nm} rail{w}',''.join(r)))
        o.append((nm+' swap2',''.join(y[i:i+2][::-1] for i in range(0,len(y),2))))
        o.append((nm+' outside-in',''.join(y[i//2] if i%2==0 else y[-1-i//2] for i in range(len(y)))))
    return o
def test_string(lm,name,x,N=1000):
    x=''.join(c for c in norm(x) if c in FU)
    res=sorted(((lm.score(t),n,t) for n,t in subst_battery(x)),reverse=True)
    print(f'== {name}: {x} ({len(x)} runes); as it stands {lm.score(x):.3f}')
    for r in res[:5]: print('   %.3f %-16s %s'%r)
    rnd=random.Random(1); best=[]
    for _ in range(N):                 # control: same runes, shuffled
        y=list(x); rnd.shuffle(y); y=''.join(y); best.append(max(lm.score(t) for n,t in subst_battery(y)))
    p=sum(b>=res[0][0] for b in best)/N
    print(f'   control (shuffled, best of same battery): median {sorted(best)[N//2]:.3f}, share as good or better {p:.3f}')
def binary(pairs,order,swap):
    aett=[FU[:6],FU[6:11],FU[11:]]; o=''
    for a,b in pairs:
        if swap: a,b=b,a
        if not(1<=a<=3): o+='.'; continue
        g=aett[order[a-1]]; o+=g[b-1] if 1<=b<=len(g) else '.'
    return o
def test_binary(lm,name,groups,N=1000):
    """groups: list of signs, each a list of (left,right) pairs per arm; all arm orders x aett orders x swap x direction"""
    def best(gr):
        R=[]
        k=max(len(g) for g in gr)
        for arm in itertools.permutations(range(k)):
            pairs=[g[i] for g in gr for i in arm if i<len(g)]
            for d in (1,-1):
                for o in itertools.permutations(range(3)):
                    for sw in (0,1):
                        t=binary(pairs[::d],o,sw); bad=t.count('.')
                        if len(t)-bad<4: continue
                        R.append((lm.score(t)-1.0*bad/len(t),arm,d,o,sw,t))
        return sorted(R,reverse=True)
    r=best(groups); print(f'== {name}: {sum(map(len,groups))} pairs')
    for q in r[:5]: print('   %.3f arms%s dir%d aett%s swap%d %s'%q)
    rnd=random.Random(2); flat=[p for g in groups for p in g]; B=[]
    for _ in range(N):
        f=flat[:]; rnd.shuffle(f); it=iter(f); B.append(best([[next(it) for _ in g] for g in groups])[0][0])
    print(f'   control (pairs shuffled): median {sorted(B)[N//2]:.3f}, share as good or better {sum(b>=r[0][0] for b in B)/N:.3f}')
if __name__=='__main__':
    recs=load(sys.argv[1]); lm=LM(recs); print(len(recs),'records,',lm.n,'runes in the model')
    held=[norm(t) for s,t in recs if s.startswith('N ')]; held=[h for h in held if '.' not in h and len(h)>=13][:400]
    v=sorted(lm.score(h[:13]) for h in held); print('real Norwegian 13-rune openings (in-sample): median %.3f, 10%% %.3f'%(v[len(v)//2],v[len(v)//10]))
    for r in 'nsi': test_string(lm,'N 352 r.21='+r,'uhblint'+r+'sloat')
    test_string(lm,'Thames mount','sberaþhtibkaierhaþabs')
    test_string(lm,'method check: Kareby orklaski (should shift to þorbiarn)','orklaski')
    test_binary(lm,'Lövsund, Brate values',[[(2,3),(3,2),(2,2),(3,2)],[(3,2),(2,2),(3,2),(1,1)],[(2,2),(2,3),(1,1)],[(2,2),(1,2)],[(2,5),(1,1)]],N=60)
    # Narsaq c: consecutive group counts as pairs
    import random as rr
    for nm,g in (('Stoklund',[3,6,3,2,1,5,3,3,3,3,3,4]),('Stoklund, last 5',[3,6,3,2,1,5,3,3,3,3,3,5])):
        pr=list(zip(g[::2],g[1::2])); print('== Narsaq c',nm,pr,[binary(pr,o,s) for o in ((0,1,2),(2,1,0)) for s in (0,1)])
        n=0; T=20000; q=rr.Random(3)
        for _ in range(T):
            h=g[:]; q.shuffle(h); pp=list(zip(h[::2],h[1::2]))
            if any('.' not in binary(pp,o,s) for o in ((0,1,2),(2,1,0)) for s in (0,1)): n+=1
        print('   shuffled groups that give only valid coordinates: %.3f'%(n/T))
