import re, subprocess, sys, collections, random, os
A='abcdefghiklmnopqrstuvwxyz_'
LM=os.environ.get('ENHG_LM', 'enhg_5.bin')  # built by build_enhg.py
def norm(t):
    t=t.lower().replace('ſ','s').replace('j','i')
    return re.sub('[^a-z]+',' ',t)
def parse(path, use_clear=True, merges=None):
    merges=merges or {}
    lines=[l.split(':',1)[1] for l in open(path).read().splitlines() if re.match(r'^L\d+:',l)]
    stream=[]  # list of ('g',) gap, ('c',ch) clear letter, ('s',sym)
    for l in lines:
        parts=re.split(r'(\[[^\]]*\])',l)
        for p in parts:
            if p.startswith('['):
                if 'deleted' in p: continue
                t=norm(p[1:-1]).strip()
                if use_clear and t and not t.endswith('...'):
                    for w in t.split():
                        stream.append(('g',)); 
                        for ch in w: stream.append(('c',ch))
                    stream.append(('g',))
                elif use_clear and t:
                    t=t.replace('...','').strip()
                    for w in t.split():
                        stream.append(('g',))
                        for ch in w: stream.append(('c',ch))
                    stream.append(('g',))
                else:
                    stream.append(('g',))
            else:
                for tok in p.split():
                    if tok in {',','.','|','/'}: stream.append(('g',))
                    else: stream.append(('s',merges.get(tok,tok)))
        stream.append(('g',))
    # collapse gaps
    out=[]
    for x in stream:
        if x[0]=='g' and out and out[-1][0]=='g': continue
        out.append(x)
    return out
def job(stream):
    syms=sorted({x[1] for x in stream if x[0]=='s'})
    si={s:i for i,s in enumerate(syms)}
    toks=[]
    for x in stream:
        if x[0]=='g': toks.append(A.index('_'))
        elif x[0]=='c': toks.append(A.index(x[1]))
        else: toks.append(100+si[x[1]])
    return syms, toks
def solve(stream, R=20, I=400000, seed=1, T0=3.0, beta=2.0, fix=None):
    syms,toks=job(stream)
    inp=f"{len(toks)} {' '.join(map(str,toks))} {len(syms)}\n"
    args=['./anns',LM,str(R),str(I),str(seed),str(T0),str(beta)]
    if fix:
        open('fix.txt','w').write('\n'.join(f'{syms.index(k)} {A.index(v)}' for k,v in fix.items() if k in syms))
        args.append('fix.txt')
    res=subprocess.run(args,input=inp,capture_output=True,text=True).stdout.strip().splitlines()
    sols=[]
    for r in res:
        p=r.split(); sc=float(p[0]); key=[int(z) for z in p[1:]]
        sols.append((sc,{syms[i]:A[key[i]] for i in range(len(syms))}))
    sols.sort(key=lambda z:-z[0])
    return sols
def render(stream,key):
    out=[]
    for x in stream:
        if x[0]=='g': out.append(' ')
        elif x[0]=='c': out.append(x[1].upper())
        else: out.append(key[x[1]])
    return re.sub(' +',' ',''.join(out)).strip()
if __name__=='__main__':
    path=sys.argv[1]; R=int(sys.argv[2]) if len(sys.argv)>2 else 20; beta=float(sys.argv[3]) if len(sys.argv)>3 else 2.0
    st=parse(path)
    sols=solve(st,R=R,beta=beta,seed=random.randint(1,10**6))
    for sc,key in sols[:5]:
        print(round(sc,1), ' '.join(f'{k}={v}' for k,v in sorted(key.items())))
        print(render(st,key)); print()
