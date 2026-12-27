"""monterrey1675, 26 Dec 2026: merges the two new blind readings (N1, N2) with the old settled files (O) by the rule fixed
before any reading (verification/RULE_reread.md). Writes merged.tsv (page, line, groups; a|b = left open) and disputes.tsv
(page, line, O, N1, N2, taken). Line numbers are those of the old settled files.
Usage (from the target folder): python3 -I scripts/merge_reread.py [OUTPUT FOLDER/]"""
import re,sys,difflib,collections
R='transcription/reread_2026-12-26/'
OUT=sys.argv[1] if len(sys.argv)>1 else R
def rdN(p):
    D=collections.OrderedDict()
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<3: continue
        k=f[0].split('_')[-1]; g=re.sub(r'\{[^}]*\}',' ',f[2])
        D.setdefault(k,[]).extend(g.split())
    return D
def rdO(p):
    D=collections.OrderedDict()
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<4 or f[1] not in 'LR': continue
        for x in re.sub(r'\{[^}]*\}',' ',f[3]).split(): D.setdefault(f[0]+f[1],[]).append((x,int(f[2])))
    return D
sk=('.',',','-','=',':','/')
M={'b':'6','~z':'z','pem':'gem','#hook':'#wave','#tau':'T','#longs':'#longs','0':'o','l':'l'}
def n1(t):
    t=re.sub(r'^~\((.*)\)$',r'~\1',t); return M.get(t,t)
def opts(t): return [n1(x.replace('?','')) for x in t.split('|') if x.replace('?','')]
O={}
for d in('0814','0703','0717'): O.update(rdO(f'transcription/{d}_cipher_settled.tsv'))
A,B=rdN(R+'N1.tsv'),rdN(R+'N2.tsv')
def al(P,Q):
    a=[opts(x)[0] if opts(x) else x for x in P]; b=[opts(x)[0] if opts(x) else x for x in Q]
    out=[]
    for op,i,j,p,q in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        n=max(j-i,q-p)
        for h in range(n): out.append((i+h if i+h<j else None,p+h if p+h<q else None))
    return out
st=collections.Counter(); outf=open(OUT+'merged.tsv','w'); dis=open(OUT+'disputes.tsv','w')
for k in O:
    o=[(x,l) for x,l in O[k] if x not in sk]; a=[x for x in A[k] if x not in sk]; b=[x for x in B[k] if x not in sk]
    oa=al([x for x,_ in o],a); ob=al([x for x,_ in o],b)
    ma={i:j for i,j in oa if i is not None and j is not None}; mb={i:j for i,j in ob if i is not None and j is not None}
    ia=collections.defaultdict(list); ib=collections.defaultdict(list)
    for m,al_ in((ia,oa),(ib,ob)):
        last=-1
        for i,j in al_:
            if i is not None: last=i
            elif j is not None: m[last].append(j)
    lines=collections.OrderedDict()
    def put(l,t): lines.setdefault(l,[]).append(t)
    for i in range(-1,len(o)):
        if i>=0:
            x,l=o[i]; ta=a[ma[i]] if i in ma else None; tb=b[mb[i]] if i in mb else None
            ox=opts(x); 
            if ta is None and tb is None: st['O only, dropped']+=1; print(k,l,x,ta,tb,'drop',sep='\t',file=dis)
            else:
                pa=opts(ta) if ta else []; pb=opts(tb) if tb else []
                if pa and pb and pa[0]==pb[0]: r=pa[0]; st['agree'+('' if r in ox else ', differs from O')]+=1
                elif pa and pb and set(pa)&set(pb): r=sorted(set(pa)&set(pb))[0]; st['overlap']+=1
                else:
                    c=[z for z in(pa,pb) if z and z[0] in ox]
                    if c and not((ta and tb) and ('?' in (ta if c[0] is pa else tb)) and '?' not in (tb if c[0] is pa else ta)): r=c[0][0]; st['one new = O']+=1
                    else: r='|'.join(dict.fromkeys([z[0] for z in(pa,pb,ox) if z])); st['open']+=1
                if r not in ox or '|' in r or not(pa and pb and pa[0]==pb[0]): print(k,l,x,ta,tb,r,sep='\t',file=dis)
                put(l,r)
        else: l=o[0][1]
        ea=[a[j] for j in ia[i]]; eb=[b[j] for j in ib[i]]
        for h in range(max(len(ea),len(eb))):
            p=opts(ea[h])[0:1] if h<len(ea) else []; q=opts(eb[h])[0:1] if h<len(eb) else []
            if p and q: r=p[0] if p==q else p[0]+'|'+q[0]; put(l,r); st['new in both']+=1; print(k,l,'-',p,q,r,sep='\t',file=dis)
            else: st['extra in one, dropped']+=1; print(k,l,'-',p,q,'drop',sep='\t',file=dis)
    for l,g in lines.items(): print(k,l,' '.join(g),sep='\t',file=outf)
print(dict(st))
