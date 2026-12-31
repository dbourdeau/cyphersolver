"""usage: python3 -I -B mesure.py key.tsv sheet.txt notice.txt
sheet: two-digit groups separated by spaces; clear words in [brackets]; '#' starts a comment line."""
import random,re,sys,unicodedata
def norm(s):
    return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
def key(p):
    t={}
    for l in open(p,encoding='utf8').read().splitlines()[1:]:
        f=l.split('\t')
        if len(f)>1 and f[1].strip(): t[str(int(f[0]))]=norm(f[1])
    return t
def sheet(p):
    out=[]
    for l in open(p,encoding='utf8'):
        if l.startswith('#'): continue
        for m in re.finditer(r'\[([^\]]*)\]|(\S+)',l):
            if m.group(1) is not None: out+=[('c',x) for x in norm(m.group(1))]
            else:
                g=m.group(2); out.append(('g',g if g=='??' else str(int(g.rstrip('?')))))
    return out
def notice(p): return norm(''.join(l for l in open(p,encoding='utf8') if not l.startswith('#')))
def align(sh,no,t):
    """list of (token,letter or None); minimal edit cost, notice ends free, ties to more group agreements"""
    n,m=len(sh),len(no); D=[[(0,0)]*(m+1)]; T=[[None]*(m+1)]
    for i in range(1,n+1):
        k,v=sh[i-1]; val=t.get(v) if k=='g' else v; row=[(i,0)]; tr=['u']; P=D[-1]
        for j in range(1,m+1):
            eq=val==no[j-1]; a=P[j-1]; b=P[j]; c=row[j-1]
            best=min(((a[0]+(not eq),a[1]-(eq and k=='g')),'d'),((b[0]+1,b[1]),'u'),((c[0]+1,c[1]),'l'),key=lambda x:x[0])
            row.append(best[0]); tr.append(best[1])
        D.append(row); T.append(tr)
    j=min(range(m+1),key=lambda x:D[n][x]); i=n; out=[]
    while i:
        s=T[i][j]
        if s=='d': i-=1; j-=1; out.append((sh[i],no[j],j))
        elif s=='u': i-=1; out.append((sh[i],None,None))
        else: j-=1
    return out[::-1]
def score(al,t,start=0):
    g=[(v,x) for (k,v),x,_ in al if k=='g'][start:]
    ok=sum(v in t and t[v]==x for v,x in g); val=sum(v in t for v,_ in g)
    return ok,val,len(g)
def main(k,s,n):
    t=key(k); sh=sheet(s); no=notice(n); ks=sorted(t); vs=[t[x] for x in ks]; rng=random.Random(19101118); W=[]
    for _ in range(200):
        x=vs[:]; rng.shuffle(x); w=dict(zip(ks,x)); W.append((w,align(sh,no,w)))
    al=align(sh,no,t)
    for name,st in (('PRIMARY',0),('secondary, from group 27',26)):
        ok,val,tot=score(al,t,st); ws=[]
        for w,a in W: o,v,_=score(a,w,st); ws.append(o/v)
        S=ok/val; b=max(ws)
        print(f'{name}: S={S:.4f} ({ok}/{val}); groups {tot}, without value {tot-val}; S2={ok/tot:.4f}; best witness {b:.4f}, mean {sum(ws)/200:.4f}; gap {S-b:.4f}'+(f'; criterion met: {S>=.85 and S-b>=.30}' if st==0 else ''))
if __name__=='__main__': main(*sys.argv[1:4])
