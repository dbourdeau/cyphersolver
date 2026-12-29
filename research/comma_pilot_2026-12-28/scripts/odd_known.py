import sys,glob,os;W=sys.argv[1];sys.path.insert(0,W)
import numpy as np,core,alto
df=np.load(W+'/v250/df.npy',mmap_mode='r');lp=np.load(W+'/v250/lp.npy')
K={'latin-974':('serlepshet',),'semur':('hnnqd',),'reims':('cepbes','orstys'),'3014':('unsoxos','snsrats','garasg9'),'2976':('srocasrc','slgosbo','nc̃pbue')}
for f in sorted(glob.glob(W+'/../known*/*.tar.gz')):
    ks=[v for k,v in K.items() if k in f]
    if not ks: continue
    P=[];T=[]
    for pg,L in alto.pages(f):
        for l,c in L: P.append(pg);T.append(l.replace('\n',' '))
    x=core.enc('\n'.join(T)+'\n');o=np.zeros((len(T)+5,7));m=core.oddness(x,df,lp,o);o=o[:m]
    ok=o[:,2]>=12; s=o[:,5]/np.maximum(o[:,6],1); med=np.median(s[ok]);mad=np.median(abs(s[ok]-med))*1.48
    print('##',os.path.basename(f)[:60],m,'lines; median %.2f spread %.2f'%(med,mad))
    pg=np.array([p for p in P]); 
    for i,t in enumerate(T):
        if any(k in t for k in ks[0]):
            near=[q for q in range(max(0,i-6),min(m,i+7)) if q!=i and ok[q]]
            print('   %-22s score %.2f z %.1f rank %d of %d | neighbours %.2f | %s'%(P[i],s[i],(med-s[i])/mad,int((s[ok]<s[i]).sum())+1,ok.sum(),np.median(s[near]) if near else 0,t[:60]))
