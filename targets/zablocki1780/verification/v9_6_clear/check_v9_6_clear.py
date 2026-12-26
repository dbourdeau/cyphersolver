"""Independent check of keys v8 and v9.6 (Claude Opus 5.6, 26 Dec 2026). Own code, from RULE_16.md. Repo files read as data.
usage: python3 -I check.py REPO/targets OUTDIR"""
import sys,re,os,unicodedata,bisect,collections,math
R,O=sys.argv[1:3]; Z8=R+'/zablocki1780/'; Z9=R+'/zablocki1789/'
STOPS=set('3371 3373 3374 3375 3377 3378 3380 3381 3382 3383'.split())
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    for a,b in {'ß':'ss','œ':'oe','æ':'ae','ł':'l'}.items(): s=s.replace(a,b)
    return ''.join(filter(str.isalnum,s))
def load(p):
    k={}; hd=None
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or not l.strip(): continue
        x=l.rstrip('\n').split('\t')
        if hd is None: hd=x; ic,iv,is_=hd.index('code'),hd.index('value'),hd.index('status'); continue
        v='' if x[is_]=='N' or x[iv]=='?' else norm(x[iv]); k[x[ic]]=(x[is_],v,x[iv])
    return k
K8=load(Z8+'key/v8/key_v8.tsv'); K9=load(Z8+'key/v9_6/key_v9_6.tsv')
bad=collections.Counter()
def cipher(p):
    g=[]
    for l in open(p,encoding='utf-8'):
        if l.lstrip()[:1] in('#',''): continue
        loc,_,b=l.rpartition('|')
        b=re.sub(r'\{[^}|]*[^\W\d][^}|]*\}(?<!\{w\})',' ',b)   # clear words written {..} in the T1T2 copies
        b=re.sub(r'(?<=\d)_(?=[a-z]\b)','',b)
        for t in b.split():
            m=re.match(r'^[≈~^]*(\d+[a-z]?)(\??)(\[sub\])?(\{w\})?$',t)
            if not m: bad[os.path.basename(p)+' '+t]+=1; continue
            if m[1] not in STOPS: g.append((m[1],bool(m[2]),loc.strip()))
    return g
def clear(p,lab=False):
    s=[]
    for l in open(p,encoding='utf-8'):
        if not l.strip() or l[0] in '#' or (l[0]=='[' and not lab): continue
        if lab: l=re.sub(r'^z373_\S+\s+','',l); l=re.sub(r'\[([^\]\s?.]+)\?\]',r'\1',l)
        s.append(re.sub(r'\[[^\]]*\]','',l))
    return norm(' '.join(s))
def align(text,vals):
    """max matched characters, then hits; sparse chain DP with a Fenwick tree; returns spans"""
    n=len(text); W=1<<13; occ={}
    T=[(0,None)]*(n+2)          # prefix max by end position: value, node
    def q(i):
        i+=1; b=(0,None)
        while i>0:
            if T[i][0]>b[0]: b=T[i]
            i-=i&-i
        return b
    def u(i,v):
        i+=1
        while i<=n+1:
            if v[0]>T[i][0]: T[i]=v
            i+=i&-i
    for i,v in enumerate(vals):
        if not v: continue
        if v not in occ: occ[v]=[m.start() for m in re.finditer('(?=%s)'%re.escape(v),text)]
        new=[]
        for s in occ[v]:
            b=q(s); new.append((s+len(v),(b[0]+len(v)*W+1,(i,s,s+len(v),b[1]))))
        for e,x in new: u(e,x)
    b=q(n); sp=[None]*len(vals); nd=b[1]
    while nd: sp[nd[0]]=(nd[1],nd[2]); nd=nd[3]
    return b[0]%W,sp
def vals(g,k,ok): return [k[c][1] if (c in k and not u and k[c][0] in ok) else '' for c,u,_ in g]
SP='SP'; SPT='SPT'
D={c:((K8[c][0] if c in K8 and K8[c][1] and v[1] else v[0]),v[1],v[2]) for c,v in K9.items()}
F=dict(K9); F['3018']=K8['3018']; F['485']=K8['485']
S=[]
for n in(48,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64):
    S.append(('A',str(n),'1789',Z9+'%s/cipher_No%s.txt'%('lot1' if n in(58,60,62,64) else 'lot2','50x' if n==48 else n),Z9+'verification/clear423/clear_No%d.txt'%n,False))
dt={'113':'15 Jun 1790','123':'27 Jul 1790','125':'3 Aug 1790','178':'12 Mar 1791','183':'29 Mar 1791','196':'12 May 1791','239':'31 Dec 1791','240':'3 Jan 1792','241':'7 Jan 1792','243':'14 Jan 1792','246':'25 Jan 1792','312':'early 1793','311':'2 Mar 1793','316':'23 Mar 1793','317':'26 Mar 1793','318':'30 Mar 1793','324':'20 Apr 1793','325':'23 Apr 1793','328':'18 May 1793','334':'11 Jun 1793','337':'2 Jul 1793','338':'16 Jul 1793','339':'24 Aug 1793','340':'Aug 1793','344':'15 Oct 1793'}
for d,ns in(('verification/',(123,178,183,240,241,312)),('verification/v8_H2/',(113,125,196,239,243,246)),('verification/v8_H3/',(311,316,317,318,324,325,328,334,337,338,339,340,344))):
    for n in ns: S.append(('B',str(n),dt[str(n)],Z8+d+'cipher_No%d.txt'%n,Z8+d+'clear_No%d.txt'%n,False))
for n in(251,253,254,256,257): S.append(('C',str(n),{251:'28 Feb 1792',253:'17 Mar 1792',254:'24 Mar 1792',256:'7 Apr 1792',257:'16 Apr 1792'}[n],Z8+'transcription/blind_T1T2/CIPHER_No%d.txt'%n,Z8+'transcription/blind_T1T2/CLEAR_No%d.txt'%n,True))
S.append(('C','301','29 Dec 1792',Z8+'tests/test_301/in/cipher_No301.txt',Z8+'tests/test_301/in/clear_No301.txt',False))
out=open(O+'/TABLE.tsv','w'); out.write('set\tno\tdate\tgroups\tv8_SP\tv96_SP\tdiff\tv8_SP%\tv96_SP%\tv8_SPT\tv96_SPT\tdiff\tv8_SPT%\tv96_SPT%\tD_SP\tdiff_D\tv96_two_back_SPT\tdiff_vs_v8_SPT\n')
gap=open(O+'/GAPS_3018_485.tsv','w'); gap.write('set\tno\tdate\tcode\tline\tprev_anchor\ttext_between\tnext_anchor\tclass\n')
W=collections.defaultdict(list); G=collections.defaultdict(collections.Counter); GL=collections.defaultdict(collections.Counter)
for st,no,date,cp,cl,lab in S:
    g=cipher(cp); t=clear(cl,lab); h={}
    for nm,k,ok in(('8SP',K8,SP),('9SP',K9,SP),('8SPT',K8,SPT),('9SPT',K9,SPT),('D',D,SP),('F',F,SPT)): h[nm]=align(t,vals(g,k,ok))[0]
    N=len(g); p=lambda a:'%.1f'%(100*a/N)
    out.write('\t'.join(map(str,[st,no,date,N,h['8SP'],h['9SP'],h['9SP']-h['8SP'],p(h['8SP']),p(h['9SP']),h['8SPT'],h['9SPT'],h['9SPT']-h['8SPT'],p(h['8SPT']),p(h['9SPT']),h['D'],h['D']-h['8SP'],h['F'],h['F']-h['8SPT']]))+'\n')
    for a,b in(('SP',h['9SP']-h['8SP']),('SPT',h['9SPT']-h['8SPT']),('D',h['D']-h['8SP']),('F',h['F']-h['8SPT'])): W[st,a].append(b)
    anc=[K8[c][1] if (not u and c in K8 and c in K9 and K8[c]==K9[c] and K8[c][0] in SP and c not in('3018','485')) else '' for c,u,_ in g]
    _,sp=align(t,anc)
    for i,(c,u,loc) in enumerate(g):
        if c not in('3018','485') or u: continue
        a=sp[i-1] if i else None; b=sp[i+1] if i+1<N else None
        if a and b: x=t[a[1]:b[0]]; o8,o9=('s','et') if c=='3018' else('ni','ne'); y=o8 if x==o8 else o9 if x==o9 else 'empty' if not x else 'es' if (c=='3018' and x=='es') else 'other'
        else: x='';y='no two anchors'
        G[st,c][y]+=1; GL[st,no,date,c][y]+=1
        gap.write('\t'.join([st,no,date,c,loc,t[a[0]:a[1]] if a else '',x,t[b[0]:b[1]] if b else '',y])+'\n')
out.close(); gap.close()
with open(O+'/GAPS_BY_LETTER.tsv','w') as f:
    f.write('set\tno\tdate\tcode\tv8_value\tv96_value\tes_3018_only\tother\tempty\tno_two_anchors\n')
    for (st,no,date,c),q in GL.items():
        a,b=('s','et') if c=='3018' else('ni','ne'); f.write('\t'.join(map(str,[st,no,date,c,q[a],q[b],q['es'],q['other'],q['empty'],q['no two anchors']]))+'\n')
for k,w in sorted(W.items()):
    up=sum(x>0 for x in w);dn=sum(x<0 for x in w);m=up+dn;pv=min(1,2*sum(math.comb(m,i) for i in range(min(up,dn)+1))/2**m) if m else 1
    print(k,'letters',len(w),'v9.6 higher',up,'lower',dn,'same',len(w)-m,'sign p=%.4g'%pv,'range',min(w),max(w))
for k,q in sorted(G.items()): print(k,dict(q))
print('unparsed tokens',sum(bad.values()),bad.most_common(12))
# the key's own evidence column, 1792 contexts
for c in('3018','485'):
    for l in open(Z8+'key/v9_6/key_v9_6.tsv',encoding='utf-8'):
        if l.startswith(c+'\t'):
            ev=re.findall(r'(No\d+|423s\d+):\S+?/\d+((?:\[[^\]]*\])+)',l); q=collections.Counter(); q2=collections.Counter()
            for a,b in ev:
                v=norm(b.split('[')[-1].split('/')[0]) or '?'; q[v]+=1
                if a[:2]=='No' and 243<=int(a[2:])<=301: q2[a+' '+v]+=1
            print('evidence column of v9.6 for',c,l.split('\t')[1],sum(q.values()),dict(q),'| 1792:',dict(q2))
