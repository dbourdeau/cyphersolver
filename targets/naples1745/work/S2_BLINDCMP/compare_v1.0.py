# S2-BLINDCMP v1.0: digit-level comparison, blind transcription vs S2_01 held-out transcription. python3 -I compare_v1.0.py BLIND HELDOUT
import sys,re
def blind(path):
    d={}
    for ln in open(path,encoding='utf-8'):
        if not ln.startswith('R8'): continue
        r,pg,l,c=ln.rstrip('\n').split('\t',3)
        c=re.sub(r'\{[^}]*\}',' ',c)
        d.setdefault(r,[]).append((pg+'/'+l,re.sub(r'[^0-9]','',c)))
    return d
def held(path):
    d={};cur=None
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if ln.startswith('#') or not ln.strip(): continue
        if ln.startswith('['): cur=ln[1:6]; d[cur]=[]; continue
        c=re.sub(r'\{[^}]*\}',' ',ln)
        s=''
        for t in c.split():
            if t=='|': continue
            if t=='/': s+='2'
            elif t=='.': s+='6'
            elif t==':': s+='8'
            else: s+=re.sub(r'[^0-9]','',t)
        d[cur].append(s)
    return d
def lev(a,b):
    # full Levenshtein with backtrace -> list of ops
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1):
            D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1]!=b[j-1]))
    i,j=n,m;ops=[]
    while i>0 or j>0:
        if i>0 and j>0 and D[i][j]==D[i-1][j-1]+(a[i-1]!=b[j-1]):
            ops.append(('='if a[i-1]==b[j-1] else 'S',i-1,j-1)); i-=1;j-=1
        elif i>0 and D[i][j]==D[i-1][j]+1: ops.append(('B',i-1,None)); i-=1   # in blind only
        else: ops.append(('H',None,j-1)); j-=1                              # in held-out only
    return D[n][m],ops[::-1]
B=blind(sys.argv[1]); H=held(sys.argv[2])
grand=[0,0,0,0,0,0]
for r in ['R8130','R8137','R8140','R8102']:
    hb=''.join(H[r]); lines=B[r]
    if r=='R8102':
        full=''.join(s for _,s in lines)
        # held-out covers only a fragment (text lines 9-10 from the full stop): locate it in the blind stream
        best=None
        for st in range(len(full)):
            for ln_ in range(len(hb)-8,len(hb)+9):
                if st+ln_>len(full): break
                dd=lev(full[st:st+ln_],hb)[0]
                if best is None or dd<best[0]: best=(dd,st,ln_)
        bb=full[best[1]:best[1]+best[2]]
        note='fragment located in blind stream at digits %d-%d of %d'%(best[1]+1,best[1]+best[2],len(full))
    else:
        bb=''.join(s for _,s in lines); note='whole letter'
    dist,ops=lev(bb,hb)
    eq=sum(1 for o in ops if o[0]=='=');S=sum(1 for o in ops if o[0]=='S');Bo=sum(1 for o in ops if o[0]=='B');Ho=sum(1 for o in ops if o[0]=='H')
    print('== %s (%s)'%(r,note))
    print('  blind digits=%d  held-out digits=%d  aligned columns=%d'%(len(bb),len(hb),len(ops)))
    print('  identical=%d  substitutions=%d  blind-only=%d  held-out-only=%d  edit distance=%d'%(eq,S,Bo,Ho,dist))
    print('  check: identical+subs+blind-only = %d+%d+%d = %d (= blind %d); identical+subs+held-only = %d+%d+%d = %d (= held %d)'%(eq,S,Bo,eq+S+Bo,len(bb),eq,S,Ho,eq+S+Ho,len(hb)))
    print('  agreement = identical / aligned columns = %d/%d = %.2f%%'%(eq,len(ops),100*eq/len(ops)))
    # differences with context
    k=0;pi=0;pj=0
    for o in ops:
        if o[1] is not None: pi=o[1]
        if o[2] is not None: pj=o[2]
        if o[0]=='=': continue
        k+=1
        print('   d%02d %s  blind[%s]=%s  held[%s]=%s   ctx blind ..%s..  held ..%s..'%(k,o[0],'' if o[1] is None else o[1]+1,'-' if o[1] is None else bb[o[1]],'' if o[2] is None else o[2]+1,'-' if o[2] is None else hb[o[2]],bb[max(0,pi-6):pi+7],hb[max(0,pj-6):pj+7]))
    for x,v in zip(range(6),[len(bb),len(hb),eq,S,Bo,Ho]): grand[x]+=v
print('== ALL FOUR: blind=%d held=%d identical=%d subs=%d blind-only=%d held-only=%d; agreement %d/%d = %.2f%%'%(grand[0],grand[1],grand[2],grand[3],grand[4],grand[5],grand[2],grand[2]+grand[3]+grand[4]+grand[5],100*grand[2]/(grand[2]+grand[3]+grand[4]+grand[5])))
