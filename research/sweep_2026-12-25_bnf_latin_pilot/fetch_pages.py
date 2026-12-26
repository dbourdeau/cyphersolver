"""Fetch front and back written pages of the manuscripts in pick50.json (or every view, mode "full"). One connection, 5 s apart, stops on repeated 429."""
import sys,json,os,time,io,requests,numpy as np,statistics as st
from PIL import Image
lo,hi,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; T0=time.time(); s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0'; last=[0]; hits=[0]; nr=[0]
def get(u):
    for _ in range(3):
        w=5-(time.time()-last[0])
        if w>0: time.sleep(w)
        last[0]=time.time(); nr[0]+=1
        try: r=s.get(u,timeout=30)
        except requests.RequestException: continue
        if r.status_code==200: return r.content
        if r.status_code==429:
            hits[0]+=1; print('429 at req',nr[0],flush=True)
            if hits[0]>3: sys.exit('STOP 429')
            time.sleep(180); continue
        if r.status_code==403: sys.exit('STOP 403')
        return b''
    return b''
def pref(a): return (a.startswith('btv1b90') or a.startswith('btv1b100'),a)
def page(a,v,c):
    W=1500 if c['width']>c['height'] else 900
    return get(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{a}/f{v}/full/{W},/0/default.jpg')
def ink(b):
    i=Image.open(io.BytesIO(b)).convert('L'); q=np.asarray(i.resize((300,int(i.height*300/i.width))),dtype=int); h,w=q.shape; q=q[h//8:h*7//8,w//10:w*9//10]
    return (abs(q[:,1:]-q[:,:-1])>22).mean()
P=json.load(open('pick50.json',encoding='utf8'))
for n in range(lo,hi):
    e=P[n]; a=sorted(e['ark'],key=pref)[0]; mf=f'man/{a}.json'
    if not os.path.exists(mf):
        b=get(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json')
        try: json.loads(b)
        except Exception: print('manifest fail',n,e['title'][:20],flush=True); continue
        open(mf,'wb').write(b)
    C=json.load(open(mf,encoding='utf8'))['items']; N=len(C)
    if mode=='full':
        k=0
        for v in range(1,N+1):
            f=f'full/{n:02d}_{v:04d}.jpg'
            if not os.path.exists(f):
                b=page(a,v,C[v-1]); k+=len(b)>5000 and open(f,'wb').write(b)>0
        print('full',n,k,N,round(time.time()-T0),flush=True); continue
    m=st.median(c['width']/c['height'] for c in C); sf=f'st2/{n:02d}.json'; S=json.load(open(sf)) if os.path.exists(sf) else {}
    for side,order in (('a',range(1,min(N,12)+1)),('z',range(N,max(N-16,0),-1))):
        for v in order:
            if sum(1 for x in S.values() if x==side)>=4: break
            if str(v) in S: continue
            if not .8<=C[v-1]['width']/C[v-1]['height']/m<=1.2: S[str(v)]='edge'; continue
            b=page(a,v,C[v-1])
            try: k=ink(b)
            except Exception: S[str(v)]='fail'; continue
            S[str(v)]='marbled' if k>.5 else 'blank' if k<.002 else 'faint' if k<.02 else side
            if S[str(v)] in('faint',side): open(f'img/{n:02d}_{v:04d}.jpg','wb').write(b)
    json.dump(S,open(sf,'w')); print(n,e['title'][:22],N,sum(1 for x in S.values() if x in('a','z')),'faint',sum(1 for x in S.values() if x=='faint'),'req',nr[0],round(time.time()-T0),flush=True)
print('CHUNK DONE',lo,hi,nr[0])
