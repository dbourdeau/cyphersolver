import json,re,sys,unicodedata
import os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+os.sep
key=json.load(open(T+'key.json'))
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('j','i').replace('v','u').replace('y','i')
    return re.sub('[^a-z]','',s)
def opts(tok):
    if re.match(r'^:\d?$',tok) or tok==':?' or tok.startswith(':') and not tok.startswith(':?'): return ['m']
    if tok.startswith('#') and len(tok)>1 and tok[1:].rstrip('?').isdigit(): return None  # code
    if tok=='.': return ['.']
    t=tok.rstrip('?')
    alts=t.split('/') if '/' in t and not t.startswith('/') else [t]
    out=[]
    for a in alts:
        if a in key: out.append(key[a].replace('y','i'))
        elif a.startswith(':'): out.append('m')
        elif a=='-': pass
        else: out.append('?')
    return out or ['?']
def parse(fn):
    """yield clauses: list of (line, idx, tok, opts) ; clause breaks at clear text"""
    clauses=[];cur=[]
    for L in open(fn,encoding='utf-8'):
        if L.startswith('#') or '|' not in L: continue
        parts=L.rstrip('\n').split('|')
        ln=parts[0]
        segs=parts[1:]
        for k,seg in enumerate(segs):
            if k%2==0:  # clear text
                c=seg.strip()
                if c and not c.startswith('(line') and not c.startswith('(dash') and not c.startswith('. (') and c not in ('\ufffd','�'):
                    if cur: clauses.append(cur);cur=[]
            else:
                toks=seg.split('[')[0].split()
                for i,t in enumerate(toks):
                    cur.append((ln,i,t,opts(t)))
    if cur: clauses.append(cur)
    return clauses
def align(cl,P):
    # semi-global: clause fully, print free ends. units: tokens with opts (skip '.', codes)
    U=[u for u in cl if u[3] is not None and u[3]!=['.']]
    n=len(U);m=len(P)
    INF=10**9
    import array
    # DP rows
    prev=[0]*(m+1)  # free start in P
    back=[]
    for i in range(1,n+1):
        o=U[i-1][3]
        cur=[INF]*(m+1); bk=bytearray(m+1)
        cur[0]=prev[0]+1; bk[0]=1
        for j in range(1,m+1):
            a=prev[j-1]+(0 if P[j-1] in o else 1)
            b=prev[j]+1   # cipher token unmatched (extra)
            c=cur[j-1]+1  # print letter missing in cipher
            if a<=b and a<=c: cur[j]=a;bk[j]=0
            elif b<=c: cur[j]=b;bk[j]=1
            else: cur[j]=c;bk[j]=2
        back.append(bk);prev=cur
    j=min(range(m+1),key=lambda j:prev[j]); cost=prev[j]; jend=j
    i=n;pairs=[]
    while i>0:
        k=back[i-1][j]
        if k==0: pairs.append((U[i-1],P[j-1]));i-=1;j-=1
        elif k==1: pairs.append((U[i-1],'-'));i-=1
        else: pairs.append((None,P[j-1]));j-=1
    pairs.reverse()
    return cost,j,jend,pairs
if __name__=='__main__':
    fn=sys.argv[1]; pr=norm(open(sys.argv[2]).read())
    for ci,cl in enumerate(parse(fn)):
        cost,j0,j1,pairs=align(cl,pr)
        dec=''.join(p[0][3][0] if p[0] else '_' for p in pairs)
        prt=''.join(p[1] for p in pairs)
        nu=sum(1 for p in pairs if p[0])
        print(f'== clause {ci} lines {cl[0][0]}-{cl[-1][0]} tokens {nu} cost {cost} ({cost/max(nu,1):.2f})')
        for k in range(0,len(dec),100):
            print('  C '+dec[k:k+100]); print('  P '+prt[k:k+100])
        mm=[(p[0][0],p[0][1],p[0][2],''.join(p[0][3]),p[1]) for p in pairs if p[0] and p[1] not in p[0][3]]
        ins=[p[1] for p in pairs if p[0] is None]
        print('  mismatches:',mm)
