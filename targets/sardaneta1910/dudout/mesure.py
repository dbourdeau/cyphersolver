"""usage: python3 -I -B mesure.py sheet.txt notice.txt [table-out.tsv]
Learns a number -> letter table from the first half of the sheet and the clear text, tests it once on the second half.
sheet: two-digit groups separated by spaces; clear words in [brackets]; '?' = doubtful, '??' = unreadable; '#' = comment line.
notice: clear text; '#' = comment line."""
import collections,random,re,sys,unicodedata
DI=('ch','ll','rr')
def norm(s):
    s=s.lower().replace('ñ','\1')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    return re.sub('[^a-zñ]','',s.replace('\1','ñ'))
def sheet(p):
    out=[]
    for l in open(p,encoding='utf8'):
        if l.startswith('#'): continue
        for m in re.finditer(r'\[([^\]]*)\]|(\S+)',l):
            if m.group(1) is not None: out+=[('c',x) for x in norm(m.group(1))]
            else:
                g=m.group(2); out.append(('g',g if g=='??' else g.rstrip('?').zfill(2)))
    return out
def notice(p): return norm(''.join(l for l in open(p,encoding='utf8') if not l.startswith('#')))
def align(sh,no,t):
    """min-cost alignment, notice ends free. Costs: letter or group left over 1 (group 1.5); a group takes one letter,
    or ch/ll/rr as one unit (+0.1): 0 if the table agrees, 1 if it disagrees, 0.5 if the number has no value."""
    n,m=len(sh),len(no); D=[[0.0]*(m+1)]; T=[[None]*(m+1)]
    for i in range(1,n+1):
        k,v=sh[i-1]; P=D[-1]; sk=1.5 if k=='g' else 1.0; val=t.get(v) if k=='g' else v
        row=[P[0]+sk]; tr=[0]
        for j in range(1,m+1):
            x=no[j-1]; c=0.0 if val==x else (0.5 if val is None else 1.0)
            o=[(P[j-1]+c,1),(P[j]+sk,0),(row[j-1]+1.0,-1)]
            if k=='g' and j>1 and no[j-2:j] in DI:
                d=no[j-2:j]; o.append((P[j-2]+0.1+(0.0 if val==d else (0.5 if val is None else 1.0)),2))
            b=min(o,key=lambda z:round(z[0],6)); row.append(b[0]); tr.append(b[1])
        D.append(row); T.append(tr)
    j=min(range(m+1),key=lambda x:round(D[n][x],6)); i=n; out=[]
    while i:
        s=T[i][j]
        if s==-1: j-=1; continue
        i-=1
        if s: j-=s; out.append((sh[i],no[j:j+s],j))
        else: out.append((sh[i],None,j))
    return out[::-1]
def count(al):
    c=collections.defaultdict(collections.Counter)
    for (k,v),x,_ in al:
        if k=='g' and v!='??' and x: c[v][x]+=1
    return c
def learn(sh,no):
    """start without any value; align, take the most frequent letter of each number (a tie gives no value), repeat"""
    t={}; seen=[]
    for _ in range(30):
        c=count(align(sh,no,t)); u={}
        for v,k in c.items():
            r=k.most_common(2)
            if len(r)==1 or r[0][1]>r[1][1]: u[v]=r[0][0]
        if u in seen: return u,c
        seen.append(u); t=u
    return t,c
def cut(sh):
    """group index where the held-out part starts: start of the cipher run nearest to half of the groups (at least 0.4, at most 0.6); else half"""
    g=0; st=[]; N=sum(k=='g' for k,_ in sh)
    for i,(k,_) in enumerate(sh):
        if k=='g':
            if i==0 or sh[i-1][0]=='c': st.append((abs(g-N/2),g,i))
            g+=1
    st=[s for s in st if .4*N<=s[1]<=.6*N]
    if st: return min(st)[1:]
    g=0
    for i,(k,_) in enumerate(sh):
        if k=='g':
            if g==N//2: return g,i
            g+=1
def score(al,t,a,b=None):
    g=[(v,x) for (k,v),x,_ in al if k=='g'][a:b]
    return sum(v in t and t[v]==x for v,x in g),sum(v in t for v,_ in g),len(g)
def test(sh,no,t,a,seed,label):
    ks=sorted(t); vs=[t[k] for k in ks]; rng=random.Random(seed); ws=[]; wx=[]
    ok,val,tot=score(align(sh,no,t),t,a)
    for _ in range(200):
        x=vs[:]; rng.shuffle(x); w=dict(zip(ks,x)); o,v,n=score(align(sh,no,w),w,a); ws.append(o/v if v else 0); wx.append(o/n)
    S=ok/val if val else 0; b=max(ws)
    print(f'{label}: S={S:.4f} ({ok}/{val}); all groups {ok/tot:.4f} ({ok}/{tot}), without value {tot-val}; best of 200 shuffled tables {b:.4f} (mean {sum(ws)/200:.4f}; on all groups best {max(wx):.4f}); gap {S-b:.4f}; criterion met: {S>=.85 and S-b>=.30 and val>=20}')
def main(s,n,out=None):
    sh=sheet(s); no=notice(n); a,i=cut(sh)
    t,_=learn(sh[:i],no)
    print(f'groups {sum(k=="g" for k,_ in sh)}; table learned on groups 1-{a}: {len(t)} numbers')
    test(sh,no,t,a,19101125,'HELD-OUT PART (decisive)')
    if out:
        with open(out,'w',encoding='utf8') as f:
            f.write('cipher\tplain\n'); f.writelines(f'{k}\t{t[k]}\n' for k in sorted(t))
if __name__=='__main__': main(*sys.argv[1:])
