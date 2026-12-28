import random,json,sys
A='abcdefghiklmnopqrstuwxyz'
norm=lambda g:g.lower().replace('ij','y').replace('ÿ','y').replace('v','u').replace('j','i')
R=[]
for l in open('transcription.tsv',encoding='utf-8'):
    if l[0]=='#' or l.startswith('vue\t'): continue
    p=(l.rstrip('\n').split('\t')+['']*6)[:6]; R.append(p)
W=[(int(p[1]),tuple(map(int,p[2].split())),norm(p[3])) for p in R if p[1]!='-' and p[4]=='']
def align(d,g):
    # d: liste de lettres, None = nombre inconnu (joker, compte a part). rend (accords, colonnes hors joker, jokers)
    n,m=len(d),len(g); D=[[0]*(m+1) for _ in range(n+1)]
    D[0][0]=(0,0,0,0)
    for i in range(n+1):
        for j in range(m+1):
            if i==j==0: continue
            c=[]
            if i and j:
                a=D[i-1][j-1]
                if d[i-1] is None: c.append((a[0],a[1],a[2],a[3]-1))
                else:
                    e=d[i-1]==g[j-1]; c.append((a[0]+(not e),a[1]-e,a[2]+1,a[3]))
            if i:
                a=D[i-1][j]
                c.append((a[0]+(d[i-1] is not None),a[1],a[2]+(d[i-1] is not None),a[3]-(d[i-1] is None)))
            if j:
                a=D[i][j-1]; c.append((a[0]+1,a[1],a[2]+1,a[3]))
            D[i][j]=min(c)
    r=D[n][m]; return -r[1],r[2],-r[3]
def score(ws,f):
    a=c=u=0
    for n,x,g in ws:
        r=align([f(n,v) for v in x],g); a+=r[0];c+=r[1];u+=r[2]
    return a/c if c else 0,a,c,u
def rule(L): return lambda n,x:L[(n-1+(x-28)//3)%24] if 28<=x<=99 else None
if __name__=='__main__':
    rnd=random.Random(1566); w=W[:]; rnd.shuffle(w); h=len(w)//2; tr,te=w[:h],w[h:]
    from collections import Counter,defaultdict
    T=defaultdict(Counter); sk=0
    for n,x,g in tr:
        if len(x)!=len(g): sk+=1; continue
        for v,c in zip(x,g): T[n,v][c]+=1
    K={k:sorted(c.items(),key=lambda t:(-t[1],t[0]))[0][0] for k,c in T.items()}
    out={'mots':len(W),'nombres':sum(len(x) for _,x,_ in W),'apprentissage':len(tr),'sautes_longueur':sk,'test':len(te),'entrees_table':len(K)}
    out['K1']=score(te,lambda n,v:K.get((n,v)))
    c=[]
    ks,vs=list(K),list(K.values())
    for _ in range(200):
        s=vs[:]; rnd.shuffle(s); P=dict(zip(ks,s)); c.append(score(te,lambda n,v:P.get((n,v)))[0])
    out['K1_temoins']={'max':max(c),'moy':sum(c)/200}
    out['K2_regle1673_test']=score(te,rule(A)); out['K2_regle1673_tout']=score(W,rule(A))
    c=[];c2=[]
    for _ in range(200):
        L=list(A); rnd.shuffle(L); c.append(score(te,rule(L))[0]); c2.append(score(W,rule(L))[0])
    out['K2_temoins_test']={'max':max(c),'moy':sum(c)/200}; out['K2_temoins_tout']={'max':max(c2),'moy':sum(c2)/200}
    ok=lambda s,t:s>=.85 and s>=t+.30
    out['K1_passe']=ok(out['K1'][0],out['K1_temoins']['max']); out['K2_passe']=ok(out['K2_regle1673_test'][0],out['K2_temoins_test']['max'])
    out['table_vs_regle']=[[k[0],k[1],v,rule(A)(*k)] for k,v in sorted(K.items()) if v!=rule(A)(*k)]
    json.dump(out,open('resultats.json','x'),indent=1,ensure_ascii=False); print(json.dumps(out,indent=1,ensure_ascii=False))
