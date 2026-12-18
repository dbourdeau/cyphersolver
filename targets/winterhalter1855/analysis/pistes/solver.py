"""Train only on seven lines. Pass all blind keys to the separate assessment script."""
from data import *
import string,random,subprocess,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
ABC=string.ascii_lowercase
languages=['fr','en','de']
letters=ABC+'0123456789_.,'
slots=sorted(token(s,d) for s in range(13) for d in range(3))
trials=['mixed','nohead','reverse','divide','padding','free','d0','d1','d2','b0','b1','b2','cross','case0','case1','case2']
def setting(mode):
    if mode=='free':return mode
    if mode.startswith(('b','d')) and len(mode)==2 or mode in ('cross','padding'):return mode
    return 'mixed'
def capital(c,k):
    # A dotted capital maps to the same basic letter as the corresponding lower-case variant
    return token(shape(c),k) if dot(c)==2 else c
def cut(r,mode):
    if mode=='reverse':return [r[::-1]]
    if mode=='nohead':return [r[4:]]
    if mode=='padding':return [[x for x in r if x!=7]]
    if mode=='divide':
        j=anchors([r])[0]
        if j is not None:return [r[:j],r[j+2:]]
    if mode.startswith('case'):
        variant=int(mode[-1])
        # case2 merges only the margins of the alphabet: numerical chevrons remain as written
        return [[capital(x,variant%2) if variant!=2 or x<30 else x for x in r]]
    return [r]
def encipher(t,mode,seed=787):
    rng=random.Random(seed)
    q=setting(mode); order=slots[:]
    rng.shuffle(order)
    if q[0] in 'db':
        p=int(q[1])
        order.sort(key=lambda i: ((dot(i)-p+2)%3 if q[0]=='b' else int(dot(i)==p)))
    if q=='cross':
        order.sort(key=lambda i:i>=30)
        order=order[:26]+order[27:]+[order[26]]
    if mode.startswith('case'):
        v=int(mode[-1]);order.sort(key=lambda i:dot(i)==2)
    if q=='padding':
        order.remove(7);order.append(7)
    key=dict(zip(letters,order))
    enc=[[key[c] for c in r] for r in t]
    if mode.startswith('case'):
        # Replace some of the first characters by their alternative form.
        for r in enc:
            for j in range(4):
                if dot(r[j])==int(mode[-1])%2 and (mode!='case2' or r[j]<30):r[j]=token(shape(r[j]),2)
    return enc,key
def synthetic(lang,mode):
    reference=(here.parent/'structure'/(lang+'.answer')).read_text().split()
    if mode.startswith('case'):
        # Use letters only, the mark indicating capitals is not a digit.
        return reference
    p=reference[:]
    prefixes={'en':'emaw john alst geor mary thos anne will rose','fr':'jean paul emma marc anne leon rose luci adam','de':'anna paul hans karl emma otto lena erik erna'}[lang].split()
    for i,r in enumerate(p):
        a=len(r)//2-3
        dig=str(1824+7*i)
        if mode=='divide':p[i]=prefixes[i]+r[4:a]+'..'+r[a+2:]
        elif mode=='padding':p[i]=r[:a]+','*3+r[a+3:]
        else:p[i]=prefixes[i]+r[4:a]+'_'+dig+'_'+r[a+6:]
    return p
def examples(lang,mode):
    cases=[]
    for kind in ['prose','fields']:
        s=(here.parent/'structure'/(lang+'.answer')).read_text().split() if kind=='prose' else synthetic(lang,mode)
        if kind=='fields' and mode=='padding':s=[r.replace(',','.') for r in s]
        if kind=='fields' and mode=='divide':s=[r.replace('.','_')for r in s]
        t,k=encipher(s,mode,seed=11373+languages.index(lang)+100*int(kind=='fields'))
        if mode=='divide':
            # 43,34 are a structural boundary whose values are not scored.
            a,b=43,34
            for z in [a,b]:
                if z in k.values():
                    alt=next(x for x in slots if x not in [a,b] and all(x not in r for r in t))
                    t=[[alt if c==z else c for c in r]for r in t]
            if kind=='fields':
                for r in t:
                    j=len(r)//2-3;r[j:j+2]=[43,34]
        if kind=='fields' and mode=='padding':
            for r in t:
                j=len(r)//2-3;r[j:j+3]=[7]*3
        if mode=='reverse':t=[r[::-1]for r in t]
        a=[]
        for r in s:
            if mode=='nohead':r=r[4:]
            if mode=='divide' and kind=='fields':j=len(r)//2-3;r=r[:j]+r[j+2:]
            if mode=='padding' and kind=='fields':r=r.replace('.','')
            a.append(''.join('#' if c.isdigit() else '_' if c in '.,' else c for c in r))
        assert list(map(len,t))==list(map(len,P))
        assert all(len(flat(cut(x,mode)))==len(y)for x,y in zip(t,a))
        cases.append((kind,t,a))
    return cases
def negative(z):
    # Preserve the first four signs, the entire 43 34 pairs and the motifs in 07/17/27.
    rng=random.Random(988+z);out=[]
    for r in P:
        x=r[:];idx=[j for j in range(4,len(r)) if r[j] not in [7,17,27,34,43]]
        a=[r[j] for j in idx];rng.shuffle(a)
        for j,c in zip(idx,a):x[j]=c
        out.append(x)
    return out
def job(lang,mode,kind,t,sp):
    seq=[cut(t[i],mode)for i in train]
    x=flat([a+[0] for a in flat(seq)])
    ident='.'.join([lang+str(sp),mode,kind])
    return f'{ident} 7927 {setting(mode)} '+fmt(x)
def make(lang,sp,nn):
    work=[]
    for mode in trials:
        for kind,t,s in examples(lang,mode):work.append(job(lang,mode,kind,t,sp))
        work.append(job(lang,mode,'photo',P,sp))
        work.append(job(lang,mode,'wff',W,sp))
        for z in range(nn):work.append(job(lang,mode,'mix'+str(z),negative(z),sp))
    return work
def run(lang,sp,nn,nr,it):
    lines=make(lang,sp,nn)
    r=subprocess.run(['./search','../structure/'+lang+str(sp),str(nr),str(it)],input='\n'.join(lines)+'\n',text=True,check=True,capture_output=True)
    assert len(r.stdout.splitlines())==len(lines)
    print(lang,sp,len(lines),'fits',flush=True)
    return r.stdout
if __name__=='__main__':
    nn,nr,it=map(int,sys.argv[1:4])
    label=sys.argv[4]
    with ThreadPoolExecutor(max_workers=4)as pool:
        jobs=[pool.submit(run,lang,sp,nn,nr,it) for sp in [0,1] for lang in languages]
        text=''.join(f.result()for f in jobs)
    Path(label+'.fits').write_text(text)
    dump(label+'.experiment.json',dict(negative=nn,restarts=nr,steps=it,fit_lines=[i+1 for i in train],
        challenge=[i+1 for i in test],sha256=hashlib.sha256(text.encode()).hexdigest()))
