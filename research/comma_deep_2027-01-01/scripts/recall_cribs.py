"""Plants coded stock phrases, with letters misread, in plain text and asks cribs.py for them. usage: recall_cribs.py flat_file vocab_dir
Phrases are replaced in the middle of ordinary lines; each letter is misread with the given chance, as CONF says (half look-alikes, half any letter), 5% of letters lost. Reports the share found with the right key at each score."""
import sys,numpy as np,cribs as C,fl
f,v=sys.argv[1:3];C.init(v);core=fl.core;A=core.A;r=np.random.default_rng(4);B=next(fl.books(f));X,ln,M,st,E=C.X,C.ln,C.M,C.st,C.E
real=[i for i,m in enumerate(M) if m[1]]
for lo,hi in((6,8),(9,11),(12,30)):
    for e in(0,.15,.3,.45):
        T=0;H={11:0,14:0,17:0,20:0}
        for _ in range(400):
            p=real[r.integers(len(real))]
            while not lo<=len(M[p][3])<=hi:p=real[r.integers(len(real))]
            w=''
            for c in M[p][3]:
                u=r.random()
                if u<.05 and e:continue
                if u<.05+e:
                    q=C.CONF[core.IX[c],1:].copy();q[core.IX[c]-1]=0;q=q/q.sum();c=A[r.choice(23,p=q) if r.random()<.5 else r.integers(23)]
                w+=c
            L=r.integers(5,len(B.L)-5);ctx=' '.join(B.L[L-2:L])+' '+w+' '+' '.join(B.L[L:L+2]);x=core.enc(ctx);y=x[(x>0)&(x<24)].astype(np.int64)
            bg=np.bincount(y,minlength=24)[1:]+5.;bg=bg/bg.sum();bg=.5*bg+.5*np.bincount(B.x[(B.x>0)&(B.x<24)],minlength=24)[1:]/max(1,((B.x>0)&(B.x<24)).sum());S=np.zeros((24,24));S[1:,1:]=np.log(C.CONF[1:,1:]/bg.clip(1e-4));o=np.zeros((9999,4),np.int64)
            m=C.scan(y,X,ln,st,E,S,o,11.);T+=1;b=max([s/100 for s,q,_,_ in o[:m] if M[q][:3]==M[p][:3]] or [0])
            for t in H:H[t]+=b>=t
        print(f'{lo}-{hi} letters, {e:.0%} misread:',{t:round(h/T,2) for t,h in H.items()},flush=True)
