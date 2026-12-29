import json,re,os,unicodedata
B='./'
K=json.load(open(B+'control_key.json',encoding='utf-8'));inv={v:k for k,v in K['key'].items()};cnt=K['count']
n=lambda s:re.sub(r"[^a-z ]",'',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace("'",' ')) if unicodedata.category(c)!='Mn')).strip()
def eq(a,b):
    a,b=n(a),n(b);A,Bb=a.split(),b.split()
    if a==b or b in A:return True
    x=A[-1] if A else '';return len(b)>=5 and len(x)>=5 and x[:max(4,len(b)-3)]==b[:max(4,len(b)-3)]
S={}
for r in('r1','r2','r3'):
    p=B+r+'.json'
    if not os.path.exists(p):continue
    a=json.load(open(p,encoding='utf-8'))['set2'];S[r]=a;R=[]
    for c,v in a.items():
        if c in inv and cnt[inv[c]]>=2:R.append((v.get('confidence',0),eq(v['reading'],inv[c]),any(eq(x,inv[c]) for x in v.get('alternatives',[])),c,inv[c],v['reading']))
    print(r,'control words',len(R),'right %.0f%%'%(100*sum(x[1] for x in R)/len(R)),'right or in alternatives %.0f%%'%(100*sum(x[1] or x[2] for x in R)/len(R)))
    for lo,hi in((75,101),(50,75),(30,50),(0,30)):
        g=[x for x in R if lo<=x[0]<hi]
        if g:print('   said %d-%d%%: %d words, right %.0f%%'%(lo,hi-1,len(g),100*sum(x[1] for x in g)/len(g)))
    if r=='r1':print([(x[4],x[5]) for x in R if not x[1]][:30])
rs=list(S)
for i in range(len(rs)):
    for j in range(i+1,len(rs)):
        z=[(eq(S[rs[i]][c]['reading'],inv[c]),) for c in S[rs[i]] if c in S[rs[j]] and c in inv and cnt[inv[c]]>=2 and (eq(S[rs[i]][c]['reading'],S[rs[j]][c]['reading']) or eq(S[rs[j]][c]['reading'],S[rs[i]][c]['reading']))]
        print(rs[i],rs[j],'agree on',len(z),'right when they agree %.0f%%'%(100*sum(q[0] for q in z)/len(z)))
