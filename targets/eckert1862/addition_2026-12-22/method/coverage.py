"""coverage.py: Official Records pages held on disk, per volume and part, all scans together.
A page counts as FOUND when its running-head number was read in at least one scan; IN TEXT when it lies between two numbers and the text there is
long enough for all pages between them (in at least one scan); SHORT when in every scan the text between the numbers is too short (tables or a lost page)."""
import pickle,sys,csv,collections,statistics; sys.path.insert(0,'output/cipher_no10_2026-12-22/round2')
from volid import vote,O
D=pickle.load(open(O+'pages.pkl','rb')); NAVY=('navy/','orn_','mmoir','sbornik','spyof')
STR={'I':dict([(v,1) for v in list(range(1,10))+[13,14,15,18,21,33,44,53]]+[(v,2) for v in(10,16,17,19,20,22,23,25,26,28,29,35,37,43,45,48,49,50,51,52)]+[(v,3) for v in(11,12,24,27,31,32,36,39,40,42,46,47)]+[(30,4),(34,4),(38,5),(41,4)]),'II':{v:1 for v in range(1,9)},'III':{v:1 for v in range(1,6)},'IV':{v:1 for v in range(1,4)}}
HAND={'warofrebellion111unit':('I',11,1),'cu31924079609560':('I',11,1),'warofrebellion121unit':('I',12,1),'cu31924077725921':('I',12,1),'cu31924077725947':('I',47,1),'warofrebellion014701rootrich':('I',47,1),'cu31924077723025':('I',48,2),
 'cu31924077725913':('I',1,1),'cu31924077730160':('I',10,1),'cu31924077730178':('I',6,1),'cu31924079609594':('I',16,1),'cu31924077728248':('I',17,1),'cu31924079575233':('II',8,1),'cu31924079618785':('I',46,3),'warofrebellion014103rootrich':('I',41,3),
 'warofrebellion0121rootrich':('I',21,1),'cu31924079893701':('I',12,2),'warofrebellionco0011unit_d1c1':('I',11,2),'cu31924079622159':('index',0,0),'cu31924079622167':('index',0,0)}
def ident(f,C):
    k=f.split('/')[-1].replace('_djvu','').replace('.txt','').replace('or_xlv1_','')
    if k in HAND: return HAND[k]
    if k.startswith('cornell'): return ('I',45,1)
    c,s=vote(open(f,errors='ignore').read().split('\n')); ser=s.most_common(1)
    ser=ser[0][0].replace('l','I').replace('1','I').replace('T','I') if ser and ser[0][1]>=8 else 'I'
    ser={'m':'III','n':'II'}.get(ser,ser); v=collections.Counter()
    for (a,p),n in c.items(): v[a]+=n
    top=[a for a,n in v.most_common(3) if n>=8]; a=top[0]
    if a==40 and len(top)>1: a=top[1]
    p=collections.Counter({p:n for (x,p),n in c.items() if x==a and p}).most_common(1)
    return (ser,a,1 if STR[ser].get(a)==1 else p[0][0] if p else 0)
if __name__=='__main__':
    V=collections.defaultdict(list)
    for f,(t,C,W) in D.items():
        if any(x in f for x in NAVY) or (len(C)<10 and 'd1c1' not in f and '9622159' not in f and '9622167' not in f): continue
        V[ident(f,C)].append((f,C,W))
    out=[]; pickle.dump({f:k for k,x in V.items() for f,_,_ in x},open(O+'ident.pkl','wb'))
    def runs(s):
        s=sorted(s); r=[]
        for x in s:
            if r and x==r[-1][1]+1: r[-1][1]=x
            else: r.append([x,x])
        return ', '.join(str(a) if a==b else f'{a}-{b}' for a,b in r)
    for k in sorted(V,key=lambda k:(k[0],k[1],k[2])):
        found=set(); ok=set(); sh=set(); last=0; first=9999
        for f,C,W in V[k]:
            if not C: continue
            d=statistics.median([(C[i+1][1]-C[i][1])/(C[i+1][0]-C[i][0]) for i in range(len(C)-1)]); found|={n for n,_ in C}; last=max(last,C[-1][0]); first=min(first,C[0][0])
            for (a,x),(b,y) in zip(C,C[1:]):
                n=b-a
                if n>1: (ok if (y-x)/d>=n-.45-.06*n else sh).update(range(a+1,b))
        sh=sh-found-ok; rest=set(range(first,last+1))-found-ok-sh
        out.append((k[0],k[1],k[2] if STR.get(k[0],{}).get(k[1],1)>1 else '',len(V[k]),first,last,len(found),len(ok-found),len(sh),runs(sh),' '.join(sorted({f.split('/')[-1].replace('_djvu','').replace('.txt','') for f,_,_ in V[k]}))))
    csv.writer(open(O+'or_pages_covered.tsv','w'),delimiter='\t',lineterminator='\n').writerows([('series','volume','part','scans','first_page_number','last_page_number','pages_found_by_number','pages_in_text_without_number','pages_short_or_missing','which','files')]+out)
    have={(o[0],o[1],o[2] or 1) for o in out}
    print('not on disk:',[(s,v,p) for s in STR for v,n in STR[s].items() for p in range(1,n+1) if (s,v,p) not in have])
    for o in out: print(*o[:9],o[9][:150])
    print(sum(o[6] for o in out),sum(o[7] for o in out),sum(o[8] for o in out))
