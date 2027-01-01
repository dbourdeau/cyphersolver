# reads only the catalogue fields of every CoMMA record: jump most of the way over each text, then look for the next record
import sys,json,re,threading,time,http.client,urllib.request,queue
from urllib.parse import urlsplit
SZ=[3652497716,3293308741,4696194251,4583788162,4435360644,4014749471,2145096365];SEG=int(sys.argv[1]);NW=int(sys.argv[2]);LIM=int(sys.argv[3]) if len(sys.argv)>3 else 0
url={};lk=threading.Lock();N=[0,0]
class R(urllib.request.HTTPRedirectHandler):
    def redirect_request(s,*a):return None
def sign(f,old=None):
    with lk:
        if url.get(f)==old:
            for t in range(6):
                try:urllib.request.build_opener(R).open(f'https://huggingface.co/datasets/comma-project/comma-jsonl/resolve/main/parts_{f:04d}.jsonl',timeout=20)
                except urllib.error.HTTPError as e:
                    if e.code in(301,302,307,308):url[f]=e.headers['Location'];break
                    time.sleep(3*t+1)
        return url[f]
MARK=b'\n{"biblissima_id"'
def work(q):
    c=None;ch=None
    def get(f,a,n):
        nonlocal c,ch
        for t in range(8):
            u=url.get(f) or sign(f);p=urlsplit(u)
            try:
                if c is None or ch!=p.netloc:c=http.client.HTTPSConnection(p.netloc,timeout=30);ch=p.netloc
                c.request('GET',p.path+'?'+p.query,headers={'Range':f'bytes={a}-{min(SZ[f],a+n)-1}','User-Agent':'research-script'});r=c.getresponse();b=r.read()
                if r.status==206:N[0]+=len(b);return b
                if r.status in(401,403):sign(f,u)
                else:time.sleep(1+t)
            except Exception:time.sleep(.5+t)
            c=None
        raise RuntimeError('failed')
    while 1:
        try:f,i,a,e=q.get_nowait()
        except queue.Empty:return
        out=[];pos=a;buf=b''
        def seek(pos,step):   # first record start at or after pos
            tail=b''
            while pos<SZ[f]:
                b=get(f,pos,step);x=(tail+b).find(MARK)
                if x>=0:return pos-len(tail)+x+1,(tail+b)[x+1:]
                tail=(tail+b)[-20:];pos+=len(b)
            return SZ[f],b''
        if a:pos,buf=seek(a-1,1<<19)
        while pos<e:
            if len(buf)<6000 and pos+len(buf)<SZ[f]:buf=get(f,pos,60000)
            x=buf.find(b'"text": "')
            if x<0:buf=get(f,pos,400000);x=buf.find(b'"text": "')
            m=json.loads(buf[:x].rstrip().rstrip(b',')+b'}');s=buf[x+9:]
            y=s.find(MARK)
            m['pos']=pos
            if y>=0:nx=pos+x+9+y+1;nb=s[y+1:]
            else:
                w=len(re.findall(rb'\s|\\n',s))+1;k=len(s)/w if w>50 else 6;est=int(max(0,m['tokens']-w)*k)
                nx,nb=seek(pos+len(buf)-20+int(est*.86),max(1<<16,min(1<<19,int(est*.2))))
            m['size']=nx-pos;out.append(m);N[1]+=1;pos,buf=nx,nb
            if LIM and len(out)>=LIM:break
        json.dump(out,open(f'meta/{f}_{i:03d}.json','w'))
q=queue.Queue()
import os
for i in range(SEG):
    for f in range(7):
        if not os.path.exists(f'meta/{f}_{i:03d}.json') or LIM:q.put((f,i,SZ[f]*i//SEG,SZ[f]*(i+1)//SEG))
z=time.time();T=[threading.Thread(target=work,args=(q,),daemon=True) for _ in range(NW)]
[t.start() for t in T]
while any(t.is_alive() for t in T) and not (LIM and time.time()-z>45):
    time.sleep(5);print(int(time.time()-z),'s',N[1],'records',N[0]>>20,'MB',q.qsize(),'left',flush=True)
