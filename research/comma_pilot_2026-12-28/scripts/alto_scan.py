"""letter-model scan of single ALTO manuscripts (the known cases)"""
import sys,glob,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,core,alto
W=os.path.dirname(os.path.abspath(__file__));N,DEC,REAL=core.systems();df=np.load(W+'/v250/df.npy',mmap_mode='r');lp=np.load(W+'/v250/lp.npy')
out=np.zeros((400000,10),np.int64)
for f in sorted(glob.glob(sys.argv[1]+'/*.tar.gz')):
    P=[];T=[]
    for pg,L in alto.pages(f):
        for l,c in L: P.append(pg);T.append(l.replace('\n',' '))
    t='\n'.join(T)+'\n';x=core.enc(t);m=core.scan(x,df,lp,DEC,2,8,out,len(out));st=np.concatenate([[0],np.flatnonzero(x==core.NL)+1])
    r=[(int(o[7])*int(o[6])/1000,N[o[2]],o) for o in out[:m] if o[7]>350 and o[6]>=8 and o[8]>-3000]
    print('##',os.path.basename(f)[-60:-7],len(set(P)),'pages',len(T),'lines | real',sum(o[2]<REAL for _,_,o in r),'control',sum(o[2]>=REAL for _,_,o in r))
    for s,n,o in sorted(r,key=lambda a:-a[0])[:7]:
        if o[2]<REAL:
            i=int(np.searchsorted(st,o[0]));print('   %5.1f %-13s %s | %s | %s'%(s,n,P[i],T[i][:70],core.decode(T[i][:70],n,DEC,N)))
