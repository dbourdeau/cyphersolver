import json,glob,re,time,threading,queue,collections as C,sys
sys.argv=['x','1','1'];src=open('hop.py',encoding='utf8').read().split('def work')[0];exec(src)
RR=[]
for f in sorted(glob.glob('meta/*.json')):
    for m in json.load(open(f)):m['f']=int(re.search(r'(\d)_',f)[1]);RR.append(m)
RR.sort(key=lambda m:(m['f'],m['pos']))
print('per file',C.Counter(m['f'] for m in RR));bad=sum(a['f']==b['f'] and a['pos']+a['size']!=b['pos'] for a,b in zip(RR,RR[1:]));print('not contiguous',bad)
TG={i:5000 for i in range(6)};TG[6]=2763;need={i:TG[i]-sum(m['f']==i for m in RR) for i in TG};print(need);c=[m for m in RR if m['size']>m['tokens']*7.6+1500];print(len(c),sum(m['size'] for m in c)>>20,'MB')
c.sort(key=lambda m:-m['size']/(m['tokens']+300))
q=queue.Queue();[q.put(m) for m in c];new=[];done=[0]
import http.client
def w():
    con=None;h=None
    while 1:
        try:m=q.get_nowait()
        except queue.Empty:return
        f=m['f'];a=m['pos'];e=a+m['size']
        if need[f]<=0:continue
        for t in range(8):
            u=url.get(f) or sign(f);p=urlsplit(u)
            try:
                con=http.client.HTTPSConnection(p.netloc,timeout=40);con.request('GET',p.path+'?'+p.query,headers={'Range':f'bytes={a}-{e-1}','User-Agent':'research-script'});r=con.getresponse();b=r.read()
                if r.status==206 and len(b)==e-a:break
                if r.status in(401,403):sign(f,u)
            except Exception:time.sleep(1+t)
        else:print('FAILED',a);continue
        at=[x.start()+1 for x in re.finditer(re.escape(b'\n{"biblissima_id"'),b)]
        for x in at:
            k=json.loads(b[x:b.index(b'"text": "',x)].rstrip().rstrip(b',')+b'}');k.update(pos=a+x,f=f,size=0,ratio=m['size']/m['tokens']);new.append(k);need[f]-=1
        done[0]+=1
T=[threading.Thread(target=w,daemon=True) for _ in range(28)];[t.start() for t in T];z=time.time()
while any(t.is_alive() for t in T) and time.time()-z<95:time.sleep(1)
print(need);print('scanned',done[0],'of',len(c),'found',len(new),'total',len(RR)+len(new));print('lowest ratios with a hidden record',sorted(round(k['ratio'],1) for k in new)[:12]);json.dump(new,open('meta_extra.json','w'))
