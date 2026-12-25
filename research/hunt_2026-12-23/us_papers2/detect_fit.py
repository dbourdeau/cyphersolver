"""Fits the weights of the letter score on the development pages and the even-numbered notices. Offline."""
import numpy as np, random, re, sys
sys.argv=['x']; import detect_test as d; D=d.detect; D.P['z']=-1e9
X=[];Y=[]
for _,_,t in d.DEV: D.FE.clear(); D.find(t); X+=[list(f) for f in D.FE]; Y+=[0]*len(D.FE)
items=[x for i,x in enumerate(d.real+d.made) if i%2==0 and not re.search('digit|FIDES|code|alphanum|mixed',x[0])]
for i,(ty,s) in enumerate(items):
    for nz in (0,.04,.1,.18):
        for k in range(4):
            r=random.Random(i*1000+k+int(nz*100)); _,_,t=d.DEV[r.randrange(len(d.DEV))]; q=r.choice([m.start() for m in re.finditer('\n',t)]); w=d.lay(d.noise(s,nz,r),r)
            x=t[max(0,q-1500):q]+'\n'+w+t[q:q+1500]; a=min(q,1500)+1; b=a+len(w); D.FE.clear(); L=[z for z in D.find(x)]
            sel=[(c,e) for _,kd,c,e in sorted(L,key=lambda z:z[2]) if kd=='L']
            for (c,e),f in zip(sel,D.FE):
                if min(e,b)-max(c,a)>=0.5*(e-c): X.append(list(f)); Y.append(1)
X=np.array(X);Y=np.array(Y); mu,sd=X.mean(0),X.std(0)+1e-9; Z=np.c_[(X-mu)/sd,np.ones(len(X))]; w=np.zeros(Z.shape[1]); wt=np.where(Y==1,len(Y)/2/Y.sum(),len(Y)/2/(len(Y)-Y.sum()))
for _ in range(60):
    p=1/(1+np.exp(-Z@w)); g=Z.T@(wt*(p-Y))+0.5*w; H=(Z*(wt*p*(1-p))[:,None]).T@Z+0.5*np.eye(len(w)); w-=np.linalg.solve(H,g)
W=list(w[:-1]/sd)+[float(w[-1]-(w[:-1]*mu/sd).sum())]
print('pos',Y.sum(),'neg',len(Y)-Y.sum()); print('std weights',np.round(w,2)); print('WT =',[round(float(v),4) for v in W])
z=Z@w
for q in (0,1,1.5,2,2.5,3,3.5,4,5): print(q,'recall %.3f'%(z[Y==1]>q).mean(),'false per page %.2f'%((z[Y==0]>q).sum()/len(d.DEV)))
