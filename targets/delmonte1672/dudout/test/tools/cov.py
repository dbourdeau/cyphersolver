# Couverture lexicale italienne d'un relevé décodé avec une table (et témoins mélangés).
# usage: python3 -I cov.py KEY.json LEX.txt RELEVE.tsv [--mesure] [--show]
import json,sys,random,unicodedata
key=json.load(open(sys.argv[1])); lex=set()
def norm(s): return s.lower().replace('v','u').replace('j','i').replace('y','i')
for w in open(sys.argv[2]):
    w=norm(w.strip())
    if len(w)>=4: lex.add(w)
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[3])][1:]
seqs=[r[5] for r in rows]
codes=key['codes']; nulls=set(key['nulls']); special={key['punto_fermo'],key['principio_capitolo']}
assigned=set(codes)|nulls|special
def segment(s):
    # DP: coût 0 pour code assigné/null, 1 pour 3 chiffres (nomenclateur), 2 pour code 2 chiffres non assigné ou '?'
    n=len(s); best=[(10**9,None)]*(n+1); best[0]=(0,None)
    for i in range(n):
        c0=best[i][0]
        if c0>=10**9: continue
        opts=[]
        if s[i]=='3' and s[i:i+2]!='38': opts.append((1,'N',0))
        if i+2<=n:
            t=s[i:i+2]; opts.append((2,t,0 if t in assigned else 2))
        if i+3<=n and '?' not in s[i:i+3]: opts.append((3,'#'+s[i:i+3],1))
        if i+1==n: opts.append((1,'?'+s[i],2))
        for L,tok,c in opts:
            if c0+c<best[i+L][0]: best[i+L]=(c0+c,(i,tok))
    toks=[];j=n
    while j>0:
        i,tok=best[j][1]; toks.append(tok); j=i
    return toks[::-1]
segs=[segment(s) for s in seqs]
def decode(tokmap,toks):
    out=''
    for t in toks:
        if t in tokmap: out+=tokmap[t]
        elif t=='N' or t in nulls or t in special: pass
        else: out+='#'
    return out
def coverage(texts):
    tot=cov=0
    pieces=[q for t in texts for q in t.split('#') if q]   # '#' (hors table / nomenclateur) : exclu du dénominateur, coupe les mots
    for t in pieces:
        t=norm(t); n=len(t); tot+=n
        b=[0]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1]
            for L in range(4,16):
                if i-L>=0 and t[i-L:i] in lex: b[i]=max(b[i],b[i-L]+L)
        cov+=b[n]
    return cov/tot if tot else 0
if '--show' in sys.argv:
    for r,t in zip(rows,segs): print(r[0],r[3],r[4],'|',' '.join(t),'|',decode(codes,t),'|',r[7])
    sys.exit()
if '--mesure' not in sys.argv: sys.exit('refus: --mesure requis')
real=coverage([decode(codes,t) for t in segs])
rnd=random.Random(1672); ks=list(codes); vals=[codes[k] for k in ks]; wit=[]
for _ in range(200):
    v=vals[:]; rnd.shuffle(v); m=dict(zip(ks,v)); wit.append(coverage([decode(m,t) for t in segs]))
res={'couverture':round(real,4),'temoin_max':round(max(wit),4),'temoin_moy':round(sum(wit)/len(wit),4),'n_car_hors_diese':sum(len(decode(codes,t).replace('#','')) for t in segs),'n_diese':sum(decode(codes,t).count('#') for t in segs),'seuil':0.567,'critere':'couverture>=0.567 ET >= temoin_max+0.30'}
res['reussite']=res['couverture']>=0.567 and res['couverture']>=res['temoin_max']+0.30
print(json.dumps(res))
