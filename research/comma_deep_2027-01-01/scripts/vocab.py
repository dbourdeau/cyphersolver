"""Word table and letter model over all extracted books. usage: vocab.py pages_dir out_dir [workers]"""
import sys,os,glob,gzip,json,time,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
def work(a):
    k,fs,od=a;df=np.zeros(2*core.H,np.uint16);last=np.full(2*core.H,-1,np.int32);tri=np.zeros(25**3,np.int64);d=0;R=[]
    for f in fs:
        for s in gzip.open(f,'rt',encoding='utf8'):
            j=json.loads(s);t='\n'.join(l[6] for p in j['pages'] for l in p['l'])
            core.add_doc(core.enc(t),d,last,df,tri);d+=1;R.append((j['id'],os.path.basename(f),j['man'],len(j['pages']),t.count('\n')+1))
    np.save(f'{od}/df_{k}.npy',df);return tri,R
if __name__=='__main__':
    pd,od=sys.argv[1:3];n=int(sys.argv[3]) if len(sys.argv)>3 else 6;os.makedirs(od,exist_ok=True);t0=time.time()
    fs=sorted(glob.glob(pd+'/*.jsonl.gz'))
    with Pool(n) as p:Q=p.map(work,[(i,fs[i::n],od) for i in range(n)])
    df=np.zeros(2*core.H,np.uint32);tri=np.zeros(25**3,np.int64);rows=[]
    for i,(t,r) in enumerate(Q):
        q=f'{od}/df_{i}.npy';df+=np.load(q);os.remove(q);tri+=t;rows+=r
    np.save(od+'/df.npy',df);np.save(od+'/lp.npy',core.logprob(tri))
    open(od+'/docs.tsv','w',encoding='utf8').writelines('\t'.join(map(str,r))+'\n' for r in sorted(rows,key=lambda r:(r[1],r[0])))
    assert rows,'no books read';print(len(rows),'books',sum(r[4] for r in rows),'lines',sum(r[3] for r in rows),'pages',round(time.time()-t0),'s')
