"""monterrey1674, 26 Dec 2026: merges the two new blind readings (F1, F2) with the old settled files (O) by the rule fixed
before any reading (verification/RULE_reread.md, PREDICTION_1674.md). O does not count for signs it did not tell apart.
Sign names of the new readers: gP g without bar, gT / gB g with one bar (two ways of naming it), fS1 small f with one bar,
fL2 long f with two bars, t2 t with two bars, t1. t with one bar and a dot, t1H tall thin t. Writes merged.tsv (page, line,
groups; a|b = left open) and disputes.tsv (page, line, O, F1, F2, taken).
Usage (from the target folder): python3 -I scripts/merge_reread.py [OUTPUT FOLDER/]"""
import re,sys,difflib,collections,glob
R='transcription/reread_2026-12-26/'
OUT=sys.argv[1] if len(sys.argv)>1 else R
def rd(p):
    D=collections.OrderedDict()
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<3: continue
        g=re.sub(r'\{[^}]*\}|\[above\]|\[cut\]',' ',f[2]).split()
        D.setdefault(f[0],[]).extend((x,f[1]) for x in g if x not in('.',',','(',')','=','-',':'))
    return D
O=collections.OrderedDict()
for f in sorted(glob.glob('transcription/judge/*_merged.tsv')):
    for l in open(f):
        c=l.rstrip('\n').split('\t')
        for x in c[3].split():
            if x not in('.',',','=','-','(',')','#lpar','#rpar'): O.setdefault(c[0]+c[1],[]).append((x,int(re.match(r'\d+',c[2])[0])))
def n(t):
    t=t.replace('?','')
    t=re.sub(r'\^.*$','',t) if not t.startswith(('t^','~21^')) else t
    t=t.rstrip('.') if not re.match(r't\d',t) else t
    return {'~y':'y','~r':'~x','gT2':'gT','fS2':'fL2'}.get(t,t)
def opts(t): return [n(x) for x in t.split('|') if n(x)]
def fold(t):   # to the old names, 4=9
    t=re.sub(r'^gP$','g',t); t=re.sub(r'^g[TB]$','~g',t); t=re.sub(r'^f[SL]\d?$','f',t); t=re.sub(r'^t\d?H?\.?$','t',t); t={'t^':'t','#tl':'t','#sbar':'t','~p':'~p'}.get(t,t)
    return t.replace('9','4')
def oo(t): return [x.replace('?','') for x in t.split('|') if x.replace('?','')]
A,B=rd(R+'F1.tsv'),rd(R+'F2.tsv')
def al(P,Q):
    a=[fold(P[i][0]) if P[i] else '' for i in range(len(P))]; b=[fold(q[0]) if q else '' for q in Q]; out=[]
    for op,i,j,p,q in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        for h in range(max(j-i,q-p)): out.append((i+h if i+h<j else None,p+h if p+h<q else None))
    return out
st=collections.Counter(); outf=open(OUT+'merged.tsv','w'); dis=open(OUT+'disputes.tsv','w')
for k in O:
    if k not in A: print('no new reading',k); continue
    # restrict to the lines O has: align F1 with F2 first (pivot F1), then O
    a=[opts(x) for x,_ in A[k]]; la=[l for _,l in A[k]]; b=[opts(x) for x,_ in B[k]]; o=[oo(x) for x,_ in O[k]]; lo=[l for _,l in O[k]]
    ab={i:j for i,j in al(a,b) if i is not None}; oa=al(o,a); L=collections.OrderedDict(); last=None
    pend=collections.defaultdict(list)
    for i,j in oa:
        if i is not None: last=lo[i]
        if last is None: continue
        x=o[i] if i is not None else []; p=a[j] if j is not None else []; q=b[ab[j]] if j is not None and ab.get(j) is not None else []
        ok=[z for z in x if any(fold(z)==fold(y) for y in p+q)]
        if p and q and p[0]==q[0]: r=p[0]; st['agree']+=1
        elif set(p)&set(q): r=sorted(set(p)&set(q))[0]; st['overlap']+=1
        elif p and q:
            c=[z for z in(p,q) if x and z[0] in x]
            r=c[0][0] if len(c)==1 else '|'.join(dict.fromkeys([p[0],q[0]]+x[:1])); st['one = O' if len(c)==1 else 'open']+=1
        elif (p or q) and x and fold((p or q)[0])==fold(x[0]): r=(p or q)[0]; st['one new = O']+=1
        elif (p or q) and x: r='|'.join(dict.fromkeys([(p or q)[0],x[0]])); st['open']+=1
        elif x: r=None; st['O only']+=1
        else: r=None; st['one new only']+=1
        if not(p and q and p[0]==q[0] and x and fold(p[0]) in [fold(z) for z in x]): print(k,last,'|'.join(x),'|'.join(p),'|'.join(q),r,sep='\t',file=dis)
        if r: L.setdefault(last,[]).append(r)
    for l,g in L.items(): print(k,l,' '.join(g),sep='\t',file=outf)
print(dict(st))
