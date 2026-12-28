import solve,math,random,itertools
random.seed(5)
N=solve.N;lp={w:math.log(c/N) for w,c in solve.wc.items() if c>=2}
G={'abjad8':'ابجد هوز حطي كلمن سعفص قرشت ثخذ ضظغ','aiq':'ايقغ بكر جلش دمت هنث وسخ زعذ حفض طصظ','abjad4':'ابجد هوزح طيكل منسع فصقر شتثخ ذضظغ','abjad7':'ابجدهوز حطيكلمن سعفصقرش تثخذضظغ',
'alf4':'ابتث جحخد ذرزس شصضط ظعغف قكلم نهوي','alf7':'ابتثجحخ دذرزسشص ضطظعغفق كلمنهوي','alfshape':'ا بتث جحخ دذ رز سش صض طظ عغ فق ك ل م ن ه و ي','alf6':'ابتثجح خدذرزس شصضطظع غفقكلم نهوي','alf5':'ابتثج حخدذر زسشصض طظعغف قكلمن هوي','alfwest':'ابجد هوز حطي كلمن صعفض قرست ثخذ ظغش'}
G={k:v.split() for k,v in G.items()}
def score(t):
    n=len(t);B=[0]+[-1e9]*n
    for i in range(1,n+1):
        B[i]=B[i-1]-(14 if t[i-1]=='#' else 12)
        for j in range(max(0,i-8),i):
            l=lp.get(t[j:i])
            if l is not None and B[j]+l>B[i]:B[i]=B[j]+l
    return B[n]/max(1,n)
def variants(L1,L2):
    out=[]
    for nm,(a,b) in {'rtl':(L1,L2),'ltr':(L1[::-1],L2[::-1])}.items():
        for bars in (0,1):
            f=(lambda s:s.replace('1','')) if bars else (lambda s:s)
            x,y=f(a),f(b)
            for nm2,s in (('L1',x),('L2',y),('both',x+y)):
                for o in (0,1):out.append((nm,bars,nm2,o,s[o:]))
    return out
def run(L1,L2):
    best=[]
    for v in variants(L1,L2):
        s=v[4];p=[s[i:i+2] for i in range(0,len(s)-1,2)]
        if len(p)<5:continue
        for g,W in G.items():
            for order in (0,1):
                for four in ('4','3'):
                  for bb in '6789':
                    t=''
                    for q in p:
                        q=q.replace('b',bb)
                        if four=='3':q=q.replace('4','3')
                        a,b=int(q[order]),int(q[1-order]) # a group, b pos
                        t+=W[a-1][b-1] if a<=len(W) and b<=len(W[a-1]) else '#'
                    if t.count('#')>len(t)*.3:continue
                    best.append((score(t),v[:4],g,order,four,bb,t))
                    if 'b' not in s:break
    best.sort(reverse=True);return best
L1='2125323612414b511';L2='42291621424221'
b=run(L1,L2)
seen=set()
for x in b:
    if x[-1] not in seen:seen.add(x[-1]);print(round(x[0],2),*x[1:]) 
    if len(seen)>14:break
c=[]
for _ in range(120):
    s=''.join(random.sample(L1+L2,31));r=run(s[:17],s[17:]);c.append(r[0][0] if r else -99)
c.sort(reverse=True);print('controls top',[round(x,2) for x in c[:8]],'median',round(c[60],2),'p',sum(x>=b[0][0] for x in c)/120)
