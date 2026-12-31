"""Mesure unique 2672. usage: python3 -I -B mesure.py witnesses.tsv transcription_2672.txt lexique/es.json.gz
transcription: one sheet line per text line; [clear text] in brackets; two-digit groups separated by spaces;
a doubtful group ends with ?; an illegible one is ??. Doubtful groups are used at their best value."""
import gzip,json,random,re,sys,unicodedata
from collections import Counter,defaultdict
SHORT="a y o e el la lo le de en un me se su si no ni al mi te tu ya es ha he va da vd ud los las les del con por que una sus fue mas sin son hoy asi ese esa eso muy sea han hay dos fin dia alli aqui este esta esto como para pero sino cual cada tres todo toda gral hara ante solo bien caso debe buen".split()
def norm(s):
    return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
def table(p):
    d=defaultdict(Counter)
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        n,v=l.rstrip('\n').split('\t')[:2]
        v=norm(v.replace('?',''))
        if v: d[n.replace('?','')][v]+=1
    t,conf={}, {}
    for n,c in d.items():
        m=c.most_common()
        if len(m)>1: conf[n]=dict(c)
        if len(m)==1 or m[0][1]>m[1][1]: t[n]=m[0][0]
    return t,conf
def runs(p):
    """list of runs; a run = list of (group,line_no); a bracketed clear passage ends a run, a line end does not"""
    out,cur,ln=[],[],0
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        has=False
        for m in re.finditer(r'\[[^\]]*\]|\S+',l):
            t=m.group()
            if t[0]=='[':
                if cur: out.append(cur); cur=[]
            else:
                if not has: ln+=1; has=True
                cur.append((t if t=='??' else t.rstrip('?'),ln))
    if cur: out.append(cur)
    return out,ln
def accepted(run,t,LONG,SH,mx):
    """indexes of groups inside accepted chains: contiguous lexicon words, at least one of >=5 letters"""
    s,own='',[]
    for i,(g,_) in enumerate(run):
        for ch in t.get(g,'#'): s+=ch; own.append(i)
    n=len(s); NEG=-1
    # state 0 outside, 1 in chain without long word, 2 in chain with long word; maximise letters, then fewer words
    best=[[None]*3 for _ in range(n+1)]; best[0][0]=(0,0,None)
    def up(i,st,v):
        if best[i][st] is None or v[:2]>best[i][st][:2]: best[i][st]=v
    for i in range(n+1):
        if best[i][2]: a=best[i][2]; up(i,0,(a[0],a[1],(i,2,None)))
        if i==n: break
        if best[i][0]: a=best[i][0]; up(i+1,0,(a[0],a[1],(i,0,None)))
        for st in range(3):
            a=best[i][st]
            if a is None: continue
            for L in range(1,min(mx,n-i)+1):
                w=s[i:i+L]
                if '#' in w: break
                if L>=5 and w in LONG: up(i+L,2,(a[0]+L,a[1]-1,(i,st,w)))
                elif L<5 and w in SH: up(i+L,2 if st==2 else 1,(a[0]+L,a[1]-1,(i,st,w)))
    i,st=n,0; ws=[]
    while best[i][st][2]:
        pi,ps,w=best[i][st][2]
        if w: ws.append((pi,i,w))
        i,st=pi,ps
    ws.reverse(); ok={own[k] for a,b,_ in ws for k in range(a,b)}
    for k,ch in enumerate(s):
        if not any(a<=k<b for a,b,_ in ws): ok.discard(own[k])
    return ok,ws,s
def S(rs,t,first,LONG,SH,mx):
    num=den=0
    for r in rs:
        ok=None
        for i,(g,l) in enumerate(r):
            if l>=first:
                if ok is None: ok=accepted(r,t,LONG,SH,mx)[0]
                den+=1; num+=i in ok
    return num/den,num,den
def main(w,tr,lx):
    d=json.load(gzip.open(lx)); LONG={k for k,v in d.items() if len(k)>=5 and v>=3 and norm(k)==k}|{norm(k) for k,v in d.items() if len(norm(k))>=5 and v>=3}
    mx=max(map(len,LONG)); SH=set(SHORT); t,conf=table(w); rs,nl=runs(tr)
    ks=sorted(t); vs=[t[k] for k in ks]; rng=random.Random(19101116); wit=[]
    for _ in range(200):
        x=vs[:]; rng.shuffle(x); wit.append(dict(zip(ks,x)))
    print('table',len(t),'numbers; conflicts',conf); print('sheet lines with cipher',nl,'; lexicon >=5 letters:',len(LONG))
    for name,first in (('PRIMARY last 2 lines',nl-1),('secondary whole',1)):
        s,a,b=S(rs,t,first,LONG,SH,mx); ww=[S(rs,x,first,LONG,SH,mx)[0] for x in wit]; m=max(ww)
        cov=[g in t for r in rs for g,l in r if l>=first]
        print(f'{name}: S={s:.4f} ({a}/{b}); valued {sum(cov)}/{len(cov)}; best witness {m:.4f}, mean {sum(ww)/200:.4f}; gap {s-m:.4f}; criterion met: {s>=.85 and s-m>=.30}')
    for r in rs:
        ok,ws,s=accepted(r,t,LONG,SH,mx); print('run lines',r[0][1],'-',r[-1][1],len(r),'groups:',s,'|',' '.join(x[2] for x in ws))
if __name__=='__main__': main(*sys.argv[1:4])
