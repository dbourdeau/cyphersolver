"""K.8668: does a sign in each left-hand spelling have a reading that starts the bird name on the right?
Sign values are learnt from eBL's Oct 2023 export (fragments.json, path as argument); chance level = words shuffled among rows."""
import json,re,sys,random,itertools,collections
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉ₓ','0123456789x')
V=collections.defaultdict(collections.Counter)
for f in json.load(open(sys.argv[1],encoding='utf-8')):
    if f['_id']=='K.8668': continue
    s=(f.get('signs') or '').split('\n')
    a=[l.split('. ',1)[1] for l in f['atf'].split('\n') if re.match(r"^\S*\d+['′]?[a-z]?\. ",l)]
    if len(a)!=len(s): continue
    for x,y in zip(a,s):
        x=re.sub(r'%\w+|\(\$_+\$\)|[\[\]#?!()⸢⸣<>*°\\]','',x); y=y.split()
        t=[w for w in re.split(r'[-.{}\s:+]+',x) if w and w not in('&','...','|','/')]
        if len(t)!=len(y): continue
        for w,z in zip(t,y):
            if '/' in z or w in('x','X'): continue
            V[z][re.sub(r'[\d]+$','',w.lower().translate(SUB)).replace('ĝ','g')]+=1
S={'BA':'5'}
R=[("5'",'HUL AB2','449 575 420','ab'),("6'",'UD HUM TU','381 565 58','qa'),("7'",'GIR2 PA','10 295','ku'),("8'",'HUR GIŠ GI','401 296 85','ur'),("9'",'EDIN E2','168 324','tu'),("10'",'BA NA2','5 431','har'),
("11'",'LU2 DILI ŠU2 UGU','330 1 545 411 15','ha'),("12'",'IR URAŠ','232 535','e'),("13'",'TI TAG ŠE3','73 126 536','ma'),("14'",'ŠAR2 IB','396 535','tim'),("r1",'KIR KU6 GI','346 589 85','kir')]
n=lambda v:v.replace('e','i').translate(str.maketrans('bdgzqṭṣšs','ptkskts'+'ss'))
def vals(c): return {n(v) for x in c.split() for v,k in V['ABZ'+x].items() if k>=3 and v.isalpha()}
L=[vals(c) for _,_,c,_ in R]; W=[n(w) for *_,w in R]
def hit(vs,w): return any(v==w or (len(w)>=2 and v.startswith(w)) or (len(w)==1 and v.startswith(w) and len(v)==2) for v in vs)
for (l,nm,c,w),vs in zip(R,L): print(l,nm,w,'YES' if hit(vs,n(w)) else '-','|',' ; '.join(','.join(v for v,k in V['ABZ'+x].most_common(9) if k>=3) for x in c.split()))
def run(idx,tag):
    A=[[hit(L[i],W[j]) for j in idx] for i in idx]; obs=sum(A[k][k] for k in range(len(idx))); r=random.Random(1); N=200000; g=0; tot=0; p=list(range(len(idx)))
    for _ in range(N):
        r.shuffle(p); t=sum(A[i][p[i]] for i in range(len(idx))); tot+=t; g+=t>=obs
    print(f'{tag}: {obs} of {len(idx)} rows; shuffled average {tot/N:.2f}; as good by chance {g/N:.1%}')
run(range(11),'all rows'); run(range(10),"without r1, whose right side is damaged")
