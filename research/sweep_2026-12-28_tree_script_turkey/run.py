# generic IIIF tree scan: run.py folder pace threads workers ; folder/queue.tsv = name<TAB>manifest url
import os,sys;sys.stdout.reconfigure(encoding="utf-8")
import time,threading,requests,shutil,re
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
os.environ['OMP_NUM_THREADS']='1'
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,P);H=os.path.join(P,sys.argv[1]) if len(sys.argv)>1 else P
L=threading.Lock();T=threading.local();S=dict(rate=float(sys.argv[2]) if len(sys.argv)>2 else 100,nx=0.,hold=0.,last=0.)
def init():
    import det2,pickle;det2.M=pickle.load(open(os.path.join(P,'clf.pkl'),'rb'))
def score(f):
    import det2
    try:r=det2.page(f);return (r[0],r[2]) if r else (0,'')
    except Exception as e:return (-1,str(e))
def get(u,o=None):
    if not hasattr(T,'s'):T.s=requests.Session();T.s.headers['User-Agent']='Mozilla/5.0'
    for k in range(5):
        with L:t=max(time.time(),S['nx'],S['hold']);S['nx']=t+60/S['rate']
        time.sleep(max(0,t-time.time()))
        try:
            r=T.s.get(u,timeout=60);c=r.status_code
            if c==200:
                if o:open(o,'wb').write(r.content);return o
                return r.json()
        except Exception:c=0
        if c in(404,401):return None
        if c in(429,403,503):
            with L:
                if time.time()-S['last']>70:S['rate']=max(20,S['rate']*.8);S['hold']=time.time()+60;print('slowed',c,S['rate'],flush=True)
                S['last']=time.time()
        elif c in(400,501) and '/900,/' in u:u=u.replace('/900,/','/!900,1400/' if k==0 else '/max/')
        else:time.sleep(4)
    return None
def imgs(m):
    o=[]
    def sv(s):
        s=s[0] if isinstance(s,list) else s;return s.get('@id') or s.get('id')
    if 'items' in m:
        for c in m['items']:
            try:o.append(sv(c['items'][0]['items'][0]['body']['service']))
            except Exception:pass
    else:
        for q in m.get('sequences',[]):
            for c in q.get('canvases',[]):
                try:o.append(sv(c['images'][0]['resource']['service']))
                except Exception:pass
    return o
def main():
    for d in('tmp','hits'):os.makedirs(os.path.join(H,d),exist_ok=True)
    D=os.path.join(H,'done.tsv');nt,nw=int(sys.argv[3]),int(sys.argv[4])
    with ProcessPoolExecutor(nw,initializer=init) as X,ThreadPoolExecutor(nt) as W:
        while not os.path.exists(os.path.join(H,'STOP')):
            done={l.split('\t')[0] for l in open(D,encoding='utf8')} if os.path.exists(D) else set()
            q=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'queue.tsv'),encoding='utf8') if l.strip()];q=[x for x in q if x[0] not in done]
            if not q:break
            a,u=q[0][:2];m=get(u);I=imgs(m) if m else [];J=list(enumerate(I));K=int(os.environ.get('ENDS','0'));J=J[:K]+J[-K:] if K and len(J)>2*K else J;tag=re.sub(r'\W+','-',a)
            def one(z):
                i,s=z;f=os.path.join(H,'tmp',f'{tag}_{i}.jpg')
                if not get(s.rstrip('/')+'/full/900,/0/default.jpg',f):return i,-2
                s,b=X.submit(score,f).result()
                if s>=2.4:shutil.move(f,os.path.join(H,'hits',f'{s:05.1f}_{tag}_{i:04d}.jpg'))
                else:os.remove(f)
                return i,s
            res=list(W.map(one,J));bad=sum(s==-2 for _,s in res);top=sorted([(round(s,1),i) for i,s in res if s>=2.4],reverse=True)
            open(D,'a',encoding='utf8').write(f'{a}\t{len(J)}\t{bad}\t{len(top)}\t{top[:8]}\n');print(time.strftime('%H:%M'),a,len(I),'bad',bad,top[:8],flush=True)
if __name__=='__main__':main()
